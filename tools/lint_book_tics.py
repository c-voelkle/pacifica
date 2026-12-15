#!/usr/bin/env python3
"""
lint_book_tics.py — Book-level unnamed-tic, overuse, and punctuation-substitution analyzer.

Catches house tics that no ban list can name in advance (repeated 4-word phrases with automatic
proper-noun filtering, repeated similes, monotonous sentence openings, content words spiking
above the Monterey benchmark / corpus baseline, and layer-aware punctuation substitution such
as semicolons or colons climbing once narrative dashes drop to zero).

Usage:
    python tools/lint_book_tics.py <chapter1.md> [chapter2.md ...]
    python tools/lint_book_tics.py --layer chronicler <chapter.md>
    python tools/lint_book_tics.py --json <chapter1.md> [chapter2.md ...]
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path
from typing import Any

REV_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(REV_DIR))

import lint_prose  # noqa: E402


# Monterey benchmark baseline rates (per 1,000 words), derived from CR-112 §A3 (344 words)
BENCHMARK_PUNCT_PER_1K = {
    "semicolons": 0.0,
    "colons": 0.0,
    "em_dashes": 0.0,
    "questions": 0.0,
    "exclamations": 0.0,
    "commas": 72.7,
    "periods": 55.2,
}

# Empirical reference baselines (per 1,000 words) derived from corpus_tics_baseline.json
# POV: Dana (36 ch., 142,263w) + Conrad (29 ch., 168,284w) = 65 files, 310,547w
# Chronicler: Henry Adams (35 ch., 176,381w)
CORPUS_BASELINES_BY_LAYER: dict[str, dict[str, Any]] = {
    "pov": {
        "files": 65,
        "words": 310547,
        "punctuation_per_1k": {
            "semicolons": {"p10": 2.47, "median": 6.16, "p90": 15.03, "p95": 17.90},
            "colons": {"p10": 0.0, "median": 0.27, "p90": 0.65, "p95": 0.83},
            "em_dashes": {"p10": 0.51, "median": 3.53, "p90": 7.15, "p95": 7.96},
            "questions": {"p10": 0.0, "median": 0.0, "p90": 0.76, "p95": 1.07},
            "exclamations": {"p10": 0.0, "median": 0.0, "p90": 0.94, "p95": 1.22},
            "commas": {"p10": 49.36, "median": 92.87, "p90": 111.47, "p95": 115.07},
            "periods": {"p10": 28.88, "median": 33.56, "p90": 41.18, "p95": 46.73},
        },
        "sentence_length_mean": {"p10": 17.87, "median": 28.48, "p90": 34.20},
        "sentence_length_stdev": {"p10": 13.04, "median": 16.96, "p90": 21.39},
        "top_content_stem_per_1k": {"p10": 4.72, "median": 6.01, "p90": 9.04, "p95": 10.19},
    },
    "chronicler": {
        "files": 35,
        "words": 176381,
        "punctuation_per_1k": {
            "semicolons": {"p10": 8.01, "median": 9.55, "p90": 12.36, "p95": 13.69},
            "colons": {"p10": 0.31, "median": 1.40, "p90": 2.26, "p95": 2.69},
            "em_dashes": {"p10": 2.03, "median": 3.04, "p90": 4.18, "p95": 4.26},
            "questions": {"p10": 0.0, "median": 0.20, "p90": 0.67, "p95": 1.42},
            "exclamations": {"p10": 0.0, "median": 0.0, "p90": 0.21, "p95": 0.37},
            "commas": {"p10": 50.54, "median": 58.56, "p90": 69.34, "p95": 72.06},
            "periods": {"p10": 26.93, "median": 30.75, "p90": 35.52, "p95": 37.28},
        },
        "sentence_length_mean": {"p10": 27.94, "median": 30.14, "p90": 32.17},
        "sentence_length_stdev": {"p10": 16.55, "median": 19.14, "p90": 21.80},
        "top_content_stem_per_1k": {"p10": 5.79, "median": 7.60, "p90": 9.96, "p95": 11.04},
    },
}

# Layer-aware warning ceilings for punctuation substitution (per 1k words).
# Both semicolon ceilings stay strictly south of 10/1k per author guidance.
SUBSTITUTION_CEILINGS_BY_LAYER: dict[str, dict[str, float]] = {
    "pov": {
        "semicolons": 8.5,    # south of 10; Conrad median 3.55 (p95 6.99), Dana median 11.02
        "colons": 2.5,        # POV median 0.27 (p95 0.83)
        "exclamations": 2.0,  # POV median 0.0 (p95 1.22)
    },
    "chronicler": {
        "semicolons": 9.5,    # south of 10; Adams median 9.55 (p90 12.36)
        "colons": 4.5,        # Adams median 1.40 (p95 2.69 — ~5x POV)
        "exclamations": 1.0,  # Adams median 0.0 (p95 0.37)
    },
}

# Default exported ceilings (POV layer) for backward compatibility
SUBSTITUTION_CEILINGS: dict[str, float] = dict(SUBSTITUTION_CEILINGS_BY_LAYER["pov"])

SIMILE_RE = re.compile(
    r"\b(?:like\s+(?:a|an|the)\s+[a-z'-]+(?:\s+[a-z'-]+){0,2}"
    r"|as\s+[a-z'-]+\s+as\s+(?:a|an|the)?\s*[a-z'-]+(?:\s+[a-z'-]+){0,1}"
    r"|[a-z]{3,}\s+as\s+(?:a\s+|an\s+|the\s+)?[a-z]{3,})\b",
    re.IGNORECASE,
)
NON_SIMILE_AS_PREFIX = {
    "such", "same", "long", "soon", "well", "far", "much", "just", "even", "still", "only",
    "served", "serve", "known", "know", "acted", "act", "came", "come", "stood", "stand",
    "took", "take", "held", "hold", "used", "use", "sent", "send", "went", "left", "kept",
    "seen", "worked", "work", "rode", "lived", "spoken", "counted", "named", "treated",
}

NGRAM_STOP = {
    "the", "of", "and", "to", "in", "a", "an", "on", "at", "for", "with", "from", "by", "as",
    "he", "she", "it", "they", "his", "her", "their", "was", "were", "had", "that", "this",
    "there", "which", "who", "not", "but", "into", "out", "over", "under", "been", "would",
}

# Small built-in seed of titles and institutional proper tokens
BUILTIN_PROPER_TOKENS = {
    "united", "states", "senor", "señor", "senora", "señora",
    "don", "dona", "doña", "mrs", "mr", "ms", "dr",
    "san", "santa", "santo", "st",
}

FIRST_PERSON_I_FORMS = {"i", "i'm", "i'd", "i'll", "i've"}


def _collect_mid_sentence_caps(
    text: str,
    mid_cap_counts: collections.Counter[str],
    lower_counts: collections.Counter[str],
    cap_bigram_counts: collections.Counter[tuple[str, str]],
) -> None:
    """
    Scan sentences in `text` for mid-sentence capitalized tokens (skipping sentence-initial
    tokens and first-person 'I') and adjacent Title Case bigrams.
    """
    for _s, _e, sent in lint_prose.split_sentences_with_offsets(text):
        matches = list(lint_prose.WORD_RE.finditer(sent))
        prev_cap_tok: str | None = None
        prev_end = -1

        for idx, m in enumerate(matches):
            raw_tok = m.group(0)
            low = raw_tok.lower()
            is_upper = raw_tok[0].isupper()

            if idx == 0:
                prev_cap_tok = None
                prev_end = m.end()
                continue

            if low in FIRST_PERSON_I_FORMS:
                prev_cap_tok = None
                prev_end = m.end()
                continue

            if is_upper:
                if low not in NGRAM_STOP:
                    mid_cap_counts[low] += 1
                if prev_cap_tok is not None:
                    between = sent[prev_end : m.start()]
                    # Adjacent capitalized tokens separated only by spaces or hyphen
                    if re.fullmatch(r"[\s-]+", between):
                        if prev_cap_tok not in NGRAM_STOP and low not in NGRAM_STOP:
                            cap_bigram_counts[(prev_cap_tok, low)] += 1
                prev_cap_tok = low
            else:
                lower_counts[low] += 1
                prev_cap_tok = None

            prev_end = m.end()


def extract_proper_nouns(docs: list[dict[str, Any]]) -> tuple[set[str], set[tuple[str, str]]]:
    """
    Aggregate per-corpus proper-noun tokens and Title Case proper bigrams from
    mid-sentence capitalization counts across all analyzed documents.
    """
    mid_cap_counts: collections.Counter[str] = collections.Counter()
    lower_counts: collections.Counter[str] = collections.Counter()
    cap_bigram_counts: collections.Counter[tuple[str, str]] = collections.Counter()

    for doc in docs:
        mid_cap_counts.update(doc.get("mid_cap_counts", {}))
        lower_counts.update(doc.get("lower_counts", {}))
        cap_bigram_counts.update(doc.get("cap_bigram_counts", {}))

    proper_tokens = set(BUILTIN_PROPER_TOKENS)
    for tok, cap_cnt in mid_cap_counts.items():
        if tok in NGRAM_STOP or tok in FIRST_PERSON_I_FORMS:
            continue
        low_cnt = lower_counts.get(tok, 0)
        if cap_cnt >= 1 and cap_cnt >= (low_cnt * 0.5):
            proper_tokens.add(tok)

    proper_bigrams = {
        pair for pair, cnt in cap_bigram_counts.items()
        if cnt >= 1 and pair[0] not in NGRAM_STOP and pair[1] not in NGRAM_STOP
    }
    return proper_tokens, proper_bigrams


def is_proper_noun_4gram(
    gram: list[str],
    proper_tokens: set[str],
    proper_bigrams: set[tuple[str, str]],
) -> bool:
    """
    Return True when a 4-gram is dominated by proper nouns (>= 2 proper tokens,
    a majority of non-stopword content tokens, or an observed mid-sentence Title Case bigram).
    """
    proper_hits = sum(1 for tok in gram if tok in proper_tokens)
    if proper_hits >= 2:
        return True
    content_tokens = [tok for tok in gram if tok not in NGRAM_STOP and len(tok) > 2]
    if content_tokens and proper_hits > (len(content_tokens) / 2.0):
        return True
    for j in range(len(gram) - 1):
        if (gram[j], gram[j + 1]) in proper_bigrams:
            return True
    return False


def extract_narration_stream(path: Path, default_layer: str = "pov") -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    scenes = lint_prose.parse_document(raw, default_layer, None)
    words: list[str] = []
    sentences: list[str] = []
    similes: list[str] = []
    punct = collections.Counter()
    layer_words = collections.Counter()
    mid_cap_counts: collections.Counter[str] = collections.Counter()
    lower_counts: collections.Counter[str] = collections.Counter()
    cap_bigram_counts: collections.Counter[tuple[str, str]] = collections.Counter()

    for scene in scenes:
        for para in scene["paragraphs"]:
            layer = para["layer"]
            if layer == "document":
                continue
            narration, dialogues = lint_prose.strip_quoted_dialogue(para["text"])
            norm_full = lint_prose.normalize_quotes(para["text"])
            punct["semicolons"] += narration.count(";")
            punct["colons"] += narration.count(":")
            punct["em_dashes"] += narration.count("—")
            punct["questions"] += narration.count("?")
            punct["exclamations"] += narration.count("!")
            punct["commas"] += narration.count(",")
            punct["periods"] += narration.count(".")

            w = [x.lower() for x in lint_prose.WORD_RE.findall(norm_full)]
            words.extend(w)
            layer_words[layer] += len(w)

            # Collect mid-sentence proper-noun capitalization stats from narration and dialogue
            _collect_mid_sentence_caps(narration, mid_cap_counts, lower_counts, cap_bigram_counts)
            for _off, dlg_text in dialogues:
                _collect_mid_sentence_caps(dlg_text, mid_cap_counts, lower_counts, cap_bigram_counts)

            for m in SIMILE_RE.finditer(narration):
                cand = re.sub(r"\s+", " ", m.group(0).lower().strip())
                first_tok = cand.split()[0]
                if " as " in cand and first_tok in NON_SIMILE_AS_PREFIX:
                    continue
                similes.append(cand)

            for _s, _e, sent in lint_prose.split_sentences_with_offsets(narration):
                if lint_prose.WORD_RE.findall(sent):
                    sentences.append(sent)

    if layer_words["chronicler"] > layer_words["pov"]:
        dominant_layer = "chronicler"
    elif layer_words["pov"] > 0:
        dominant_layer = "pov"
    else:
        dominant_layer = default_layer if default_layer in SUBSTITUTION_CEILINGS_BY_LAYER else "pov"

    return {
        "file": str(path),
        "layer": dominant_layer,
        "layer_words": dict(layer_words),
        "words": words,
        "sentences": sentences,
        "similes": similes,
        "punct": dict(punct),
        "mid_cap_counts": mid_cap_counts,
        "lower_counts": lower_counts,
        "cap_bigram_counts": cap_bigram_counts,
    }


def analyze_corpus(paths: list[Path], default_layer: str = "pov") -> dict[str, Any]:
    docs = [extract_narration_stream(p, default_layer=default_layer) for p in paths]
    proper_tokens, proper_bigrams = extract_proper_nouns(docs)

    # 1. Repeated 4-grams (skip pure stopword 4-grams; separate proper-noun 4-grams)
    stylistic_counts: collections.Counter[str] = collections.Counter()
    stylistic_files: dict[str, set[str]] = collections.defaultdict(set)
    proper_counts: collections.Counter[str] = collections.Counter()
    proper_files: dict[str, set[str]] = collections.defaultdict(set)

    for doc in docs:
        w = doc["words"]
        for i in range(len(w) - 3):
            gram = w[i : i + 4]
            content_hits = sum(1 for tok in gram if tok not in NGRAM_STOP and len(tok) > 2)
            if content_hits < 2:
                continue
            key = " ".join(gram)
            if is_proper_noun_4gram(gram, proper_tokens, proper_bigrams):
                proper_counts[key] += 1
                proper_files[key].add(doc["file"])
            else:
                stylistic_counts[key] += 1
                stylistic_files[key].add(doc["file"])

    min_repeat = 2
    repeated_4grams = [
        {"phrase": k, "count": c, "files": len(stylistic_files[k])}
        for k, c in stylistic_counts.most_common(25)
        if c >= min_repeat
    ]
    proper_noun_4grams = [
        {"phrase": k, "count": c, "files": len(proper_files[k])}
        for k, c in proper_counts.most_common(25)
        if c >= min_repeat
    ]

    # 2. Repeated similes
    simile_counts: collections.Counter[str] = collections.Counter()
    for doc in docs:
        simile_counts.update(doc["similes"])
    repeated_similes = [
        {"simile": k, "count": c}
        for k, c in simile_counts.most_common(20)
        if c >= 2
    ]

    # 3. Most common 2-word sentence openings
    opener_counts: collections.Counter[str] = collections.Counter()
    total_sents = 0
    for doc in docs:
        for sent in doc["sentences"]:
            sw = [x.lower() for x in lint_prose.WORD_RE.findall(sent)]
            if len(sw) >= 2:
                total_sents += 1
                opener_counts[f"{sw[0]} {sw[1]}"] += 1
    top_openers = [
        {
            "opening": k,
            "count": c,
            "pct_of_sentences": round((c / total_sents) * 100.0, 1) if total_sents else 0.0,
        }
        for k, c in opener_counts.most_common(12)
        if c >= 2
    ]

    # 4. Content-word overuse per chapter & 5. Layer-aware punctuation profiles
    overused_by_file: list[dict[str, Any]] = []
    punct_profiles: list[dict[str, Any]] = []
    for doc in docs:
        n_words = len(doc["words"])
        per_1k = 1000.0 / n_words if n_words else 0.0
        cw_counts = collections.Counter(
            lint_prose.light_stem(w)
            for w in doc["words"]
            if len(w) > 3 and w not in lint_prose.STOPWORDS
        )
        spikes = [
            {"stem": stem, "count": cnt, "per_1k": round(cnt * per_1k, 2)}
            for stem, cnt in cw_counts.most_common(15)
            if cnt >= 3 and (cnt * per_1k) >= 4.5
        ]
        overused_by_file.append({"file": doc["file"], "words": n_words, "spikes": spikes})

        layer = doc["layer"]
        ceilings = SUBSTITUTION_CEILINGS_BY_LAYER.get(layer, SUBSTITUTION_CEILINGS)
        rates = {k: round(doc["punct"].get(k, 0) * per_1k, 2) for k in BENCHMARK_PUNCT_PER_1K}
        alerts: list[str] = []
        for k, ceiling in ceilings.items():
            if rates.get(k, 0.0) > ceiling:
                alerts.append(
                    f"{k} at {rates[k]}/1k ({layer} ceiling {ceiling}/1k; check for dash substitution)"
                )
        punct_profiles.append({
            "file": doc["file"],
            "layer": layer,
            "words": n_words,
            "rates_per_1k": rates,
            "ceilings": dict(ceilings),
            "alerts": alerts,
        })

    return {
        "files_analyzed": len(docs),
        "total_words": sum(len(d["words"]) for d in docs),
        "total_narration_sentences": total_sents,
        "repeated_4grams": repeated_4grams,
        "proper_noun_4grams": proper_noun_4grams,
        "repeated_similes": repeated_similes,
        "top_sentence_openers": top_openers,
        "content_word_spikes": overused_by_file,
        "punctuation_profiles": punct_profiles,
    }


def print_report(report: dict[str, Any]) -> None:
    print(f"=== Book-Level Tic & Overuse Audit ({report['files_analyzed']} file(s), {report['total_words']} words) ===")
    print("\n1. Repeated stylistic 4-word phrases (count >= 2; proper nouns filtered):")
    if not report["repeated_4grams"]:
        print("   none")
    for item in report["repeated_4grams"][:15]:
        print(f"   {item['count']}x ({item['files']} file(s)): \"{item['phrase']}\"")

    if report.get("proper_noun_4grams"):
        print(f"\n   [Filtered proper-noun 4-grams ({len(report['proper_noun_4grams'])} shown)]:")
        for item in report["proper_noun_4grams"][:8]:
            print(f"     {item['count']}x ({item['files']} file(s)): \"{item['phrase']}\"")

    print("\n2. Repeated similes (count >= 2):")
    if not report["repeated_similes"]:
        print("   none")
    for item in report["repeated_similes"][:10]:
        print(f"   {item['count']}x: \"{item['simile']}\"")

    print("\n3. Most common 2-word narration sentence openings:")
    if not report["top_sentence_openers"]:
        print("   none")
    for item in report["top_sentence_openers"][:10]:
        print(f"   {item['count']}x ({item['pct_of_sentences']}%): \"{item['opening']} ...\"")

    print("\n4. Overused content-word stems (>= 4.5/1k words & >= 3 hits):")
    for entry in report["content_word_spikes"]:
        print(f"   {entry['file']} ({entry['words']}w):")
        if not entry["spikes"]:
            print("     clean")
        else:
            print("     " + ", ".join(f"{s['stem']} ({s['count']}x, {s['per_1k']}/1k)" for s in entry["spikes"][:10]))

    print("\n5. Punctuation profile vs. layer ceilings (per 1k words):")
    for prof in report["punctuation_profiles"]:
        r = prof["rates_per_1k"]
        print(
            f"   {prof['file']} [{prof['layer']}]: semicolons={r['semicolons']}, colons={r['colons']}, "
            f"em-dashes={r['em_dashes']}, exclamations={r['exclamations']}, "
            f"commas={r['commas']}, periods={r['periods']}"
        )
        for alert in prof["alerts"]:
            print(f"     [ALERT] {alert}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Book-level unnamed-tic and punctuation-substitution analyzer.")
    parser.add_argument("files", nargs="+", type=Path, help="Chapter markdown file(s) to analyze.")
    parser.add_argument(
        "--layer",
        choices=("pov", "chronicler"),
        default="pov",
        help="Default narrative layer when not declared via <!-- layer: ... --> markers.",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    report = analyze_corpus(args.files, default_layer=args.layer)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_report(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
