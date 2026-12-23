#!/usr/bin/env python3
"""Voice-profile check for chapter drafts with layer and point-of-view markers.

Usage: python3 book-agent/revision/voice_check.py PATH [PATH ...]
  PATH is a chapter file or a folder of them (a section folder, e.g. manuscript/1-founding/1.1-road-west/1.1.2-monterey-split-keys/); every voice is
  measured over all the files given together.

Reads the scene lines of the manuscript (`§ slug · voice · when`, see manuscript/AGENTS.md),
or the HTML markers of older drafts (<!-- layer: pov|chronicler -->, <!-- pov: elias|caleb -->),
and checks each voice against its profile in manuscript/style/voices/<voice>.toml (the figures
below are the profiles as of 13 December 2026, and the fallback when no profile file exists):
  - Elias (POV layer): 8-12% of sentences over 40 words, mean sentence 17-26 words.
  - Caleb (POV layer): 2-5% over 40 words, mean 13-17, at least 25% under 8 words,
    "which" at most 1 per 1,000 words, "seemed/perhaps/as if" at most 1.5, none of Elias's words.
  - Chronicler: 12-15% over 40 words, mean 21-26, 6-14% under 8 words, semicolons at most 3
    and "which" at most 5 per 1,000 words; no paragraph opens with a long sentence, has two
    back to back or more than two.
A POV block without a pov: tag counts as Elias.

Rebuilt on 13 December 2026 (CR-108-R2) from the targets of the original script of 12 December,
which lived only in a session workspace. The hedge, period-idiom, opener and word-repetition
measures of that script are not rebuilt. Standard library only.
"""
import re, sys, tomllib
from pathlib import Path
VOICES = Path(__file__).resolve().parent.parent.parent / "manuscript" / "style" / "voices"
SCENE = re.compile(r"^§ \S+ · ([a-z0-9-]+) · \S+$")
W = re.compile(r"[A-Za-zÀ-ÿʻ'’-]+")
ABBR = r"(?<!\bMr\.)(?<!\bMrs\.)(?<!\bDr\.)(?<!\bSt\.)(?<!\bvol\.)(?<!\bpp\.)(?<!\bp\.)(?<!\bLt\.)(?<!\bCo\.)"
def clean(p):
    p = re.sub(r"<!--.*?-->", " ", p, flags=re.S)
    return p.replace("*", "")
def sentences(p):
    p = clean(p)
    parts = re.split(ABBR + r'(?<=[.!?])["”’]?\s+(?=["“]?[A-Z0-9])', p)
    return [s for s in parts if W.findall(s)]
def blocks(path, layers):
    cur_layer, cur_pov = None, None
    out = []
    text = re.sub(r"^\+\+\+\n.*?\n\+\+\+\n", "", open(path, encoding="utf-8").read(), flags=re.S)
    for b in text.split("\n\n"):
        b = b.strip()
        for line in b.splitlines():
            m = re.match(r"<!-- (layer|pov): (\w+) -->", line.strip())
            if m:
                if m.group(1) == "layer":
                    cur_layer = m.group(2); cur_pov = "elias" if cur_layer == "pov" else None
                else: cur_pov = m.group(2)
            s = SCENE.match(line.strip())
            if s:
                v = s.group(1); cur_layer = layers.get(v, "pov")
                cur_pov = v if cur_layer == "pov" else None
        if b.startswith("## Scene"): cur_layer, cur_pov = None, None
        if not b or b.startswith(("<!--", "#", ">", "§")) or b == "* * *" or (b.startswith("*") and b.endswith("*") and "\n" not in b and b.count("*") == 2): continue
        out.append((cur_layer, cur_pov, b))
    return out
QUOTED = re.compile(r'"[^"]*"|“[^”]*”')
def self_reference(paras):
    """The narrator's own "I": quoted speech is cut to a marker first, so another character's "I" never
    counts, and a tag after a line of speech ("...," I said) is not a sentence that opens on "I".
    "mine" is left out: in this book it is nearly always the noun."""
    cut = lambda m: "¤." if m.group(0)[:-1].rstrip()[-1:] in tuple(".!?") else "¤"
    ps = [re.sub(r"¤\.(?= I (?:said|asked|told|answered|called)\b)", "¤", QUOTED.sub(cut, clean(p))) for p in paras]
    ss = [s for p in ps for s in sentences(p)]; t = " ".join(ps); n = len(W.findall(t))
    return {"i_me_my_per_1k": round(1000 * len(re.findall(r"\b(?:I|[Mm]e|[Mm]y|[Mm]yself)\b", t)) / n, 1) if n else 0.0,
            "sent_opening_i_%": round(100 * sum(bool(re.match(r"I\b", s.strip())) for s in ss) / len(ss), 1) if ss else 0.0}
def prof(paras):
    ss = [s for p in paras for s in sentences(p)]
    L = [len(W.findall(s)) for s in ss]; t = " ".join(clean(p) for p in paras); n = len(W.findall(t))
    r = lambda rx: round(1000 * len(re.findall(rx, t, re.I)) / n, 1)
    return {"sentences": len(L), "words": n,
        "share_sent_over_40w_%": round(100 * sum(x > 40 for x in L) / len(L), 1),
        "sent_len_mean": round(sum(L) / len(L), 1),
        "share_sent_under_8w_%": round(100 * sum(x < 8 for x in L) / len(L), 1),
        "which_per_1k": r(r"\bwhich\b"), "semicolons_per_1k": round(1000 * t.count(";") / n, 1),
        "seemed_perhaps_per_1k": r(r"\b(seemed|seem|seems|perhaps|as if|as though)\b"),
        "elias_words_per_1k": r(r"\b(sum|sums|judgment|judgement|reckoning|drainage|calculation|deduce|inference)\b"),
        "dashes_per_1k": round(1000 * t.count("\u2014") / n, 1), "and_per_1k": r(r"\band\b|&"),
        "but_per_1k": r(r"\bbut\b"), "for_per_1k": r(r"\bfor\b"),
        **self_reference(paras)}
def placement(paras):
    iss = []
    for p in paras:
        L = [len(W.findall(s)) for s in sentences(p)]; lg = [j for j, x in enumerate(L) if x > 40]
        tag = clean(p)[:50].replace("\n", " ")
        if lg and lg[0] == 0: iss.append(f"opens long ({L[0]}w): {tag}…")
        if any(b - a == 1 for a, b in zip(lg, lg[1:])): iss.append(f"two long back to back: {tag}…")
        if len(lg) > 2: iss.append(f"{len(lg)} long in one paragraph: {tag}…")
    return iss
SPECS = {
 "elias": {"share_sent_over_40w_%": (8, 12), "sent_len_mean": (17, 26)},
 "caleb": {"share_sent_over_40w_%": (2, 5), "sent_len_mean": (13, 17), "share_sent_under_8w_%": (25, 60),
           "which_per_1k": (0, 1), "seemed_perhaps_per_1k": (0, 1.5), "elias_words_per_1k": (0, 0)},
 "chronicler": {"share_sent_over_40w_%": (12, 15), "sent_len_mean": (21, 26), "share_sent_under_8w_%": (6, 14),
                "semicolons_per_1k": (0, 3), "which_per_1k": (0, 5)},
}
PROFILES = {p.stem: tomllib.loads(p.read_text(encoding="utf-8")) for p in sorted(VOICES.glob("*.toml"))}
for v, prof_ in PROFILES.items():
    SPECS[v] = {k: tuple(x) for k, x in prof_.get("targets", {}).items()}
LAYERS = {v: p.get("layer", "pov") for v, p in PROFILES.items()}
LAYERS.setdefault("chronicler", "chronicler")
files = []
for a in sys.argv[1:]:
    p = Path(a)
    files += sorted(x for x in p.glob("*.md") if x.name not in ("notes.md", "brief.md", "research.md", "outline.md")) if p.is_dir() else [p]
if not files: sys.exit(__doc__)
B = [x for f in files for x in blocks(f, LAYERS)]
groups = {}
for l, p, b in B:
    g = "chronicler" if l == "chronicler" else p if l == "pov" else None
    if g: groups.setdefault(g, []).append(b)
for g, paras in groups.items():
    if g not in SPECS: print(f"== {g}: no profile in manuscript/style/voices/"); continue
    pr = prof(paras); print(f"== {g}: {pr['sentences']} sentences, {pr['words']} words (one sentence = {100/pr['sentences']:.1f} pts)")
    for k, (lo, hi) in SPECS[g].items():
        v = pr[k]; print(f"  {'OK ' if lo <= v <= hi else 'OUT'} {k:26} {v:>6}  target {lo}-{hi}")
    if g == "chronicler" or PROFILES.get(g, {}).get("placement"):
        for m in placement(paras): print("  PLACEMENT", m)
