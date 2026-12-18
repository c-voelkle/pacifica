#!/usr/bin/env python3
"""Walk-on introductions: physique words shared too often, and one introduction shape repeated (PROCEDURE.md, the walk-on rule).

  python3 tools/lint_walkons.py [--section SLUG ...]

Reads every drafted scene in reading order and lists three kinds of hit:

  build   a build word describing a person ("a narrow man", "a big Hawaiian", "He was lean")
  intro   the introduction formula "… was a <words> man/woman" ("He was a stout, square man")
  age     a rounded age ("forty or so", "near forty", "forty-odd", "in his forties")

Physical description is wanted; what it checks is that it stays distinct. It fails (exit 1) when a
section or chapter goes over the caps in manuscript/style/walkons.toml: the same physique word on
more than two characters (scenes) a section, and the introduction formula or a rounded age more than
once a chapter. A build word repeated inside one scene (a handle for the same person) counts once.
Locked chapters are listed but never fail on their own. Repeats across sections are listed as
watch items, never failures. With --section, failures are reported for those sections only; the
cumulative tables still cover every drafted section, since the formula shows only across them.

Standard library only; reads the manuscript through tools/outline.py.
"""
import argparse
import re
import signal
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outline  # noqa: E402

CONFIG = outline.MS / "style" / "walkons.toml"
SENT = re.compile(r"(?<=[.!?])[\"”’)]*\s+(?=[\"“‘(]?[A-Z0-9ʻ])")
TOKEN = re.compile(r"[A-Za-zÀ-ÿʻ'’-]+|,")
# Words that end the run of modifiers between a build word (or "was a") and its noun.
BREAK = set("""the a an of from to in on at with by for as was were is his her their its that which who
whom he she they it had have has than into over under through about after before when while where not
no but or so if then there this these those him them me my your our up down out off
two three four five six seven eight nine ten eleven twelve twenty thirty forty fifty sixty hundred
dozen score""".split())
NOT_SUBJECT = {"there", "it", "this", "that", "here", "what"}  # "There was a man …" is not the formula
NUMS = "twenty|thirty|forty|fifty|sixty|seventy|eighty"
AGE = re.compile(
    rf"\b(?:(?:{NUMS})(?:-\w+)?(?: or so| or thereabouts|-odd)|near (?:{NUMS})|"
    rf"in (?:his|her) (?:twenties|thirties|forties|fifties|sixties|seventies|eighties))\b", re.I)
NOT_AGE = set("""men women people wagons miles yards feet dollars head horses mules years days weeks months
ships boats tons pounds times rifles guns shots families souls hands carts""".split())


def load_config():
    cfg = tomllib.loads(CONFIG.read_text(encoding="utf-8"))
    return (cfg.get("caps", {}), {w.lower() for w in cfg["build"]}, {w.lower() for w in cfg["person"]})


def sentences(prose):
    prose = re.sub(r"<!--.*?-->", "", prose, flags=re.S)
    for block in re.split(r"\n\s*\n", prose.strip()):
        b = " ".join(l.strip() for l in block.splitlines()).strip()
        if b and not b.startswith(">"):
            yield from (s.strip() for s in SENT.split(b) if s.strip())


def noun_after(toks, i, person, limit, least=0):
    """Index of a person noun within `limit` modifiers after toks[i] (and at least `least`), or None."""
    n = 0
    for j in range(i + 1, len(toks)):
        t = toks[j].lower().strip("'’")
        if t in (",", "and"):
            continue
        if t in person:
            return j if n >= least else None
        if t in BREAK:
            return None
        n += 1
        if n > limit:
            return None
    return None


def hits_in(sentence, build, person):
    toks = TOKEN.findall(sentence)
    low = [t.lower().strip("'’") for t in toks]
    out = []
    for i, t in enumerate(low):
        if t in build and noun_after(toks, i, person, 3) is not None:
            out.append(("build", t))
        elif t in build and i >= 2 and low[i - 1] == "was" and low[i - 2] in ("he", "she"):
            out.append(("build", t))
        if (t == "was" and i + 1 < len(low) and low[i + 1] in ("a", "an") and (i == 0 or low[i - 1] not in NOT_SUBJECT)
                and noun_after(toks, i + 1, person, 6, least=1) is not None):
            out.append(("intro", "was a … " + low[noun_after(toks, i + 1, person, 6, least=1)]))
    for m in AGE.finditer(sentence):
        nxt = sentence[m.end():].split()
        w = nxt[0].lower().strip(",.;:") if nxt else ""
        if m.group(0).lower().endswith(("or so", "-odd", "thereabouts")) and (
                w in NOT_AGE or (w.endswith("s") and w not in ("was", "his", "as", "is", "has"))):
            continue  # "forty-odd Indians": a count, not an age
        out.append(("age", m.group(0).lower()))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--section", action="append", default=[], help="report failures for this section only (slug or number)")
    args = ap.parse_args(argv)
    caps, build, person = load_config()
    cap_build = caps.get("build_per_section", 1)
    cap_intro = caps.get("intro_per_chapter", 1)
    cap_age = caps.get("age_per_chapter", 1)
    _, sections, _ = outline.load_book()
    rows = [(sec, ch, sc) for sec in sections if not sec.planned for ch in sec.chapters for sc in ch.scenes if sc.prose.strip()]
    hits = []  # (sec, ch, sc, kind, key, sentence)
    for sec, ch, sc in rows:
        for s in sentences(sc.prose):
            for kind, key in hits_in(s, build, person):
                hits.append((sec, ch, sc, kind, key, s))
    scope = set(args.section)
    in_scope = lambda sec: not scope or sec.slug in scope or sec.number in scope
    locked = lambda ch: bool(ch.meta.get("locked"))
    fails = []
    # build words: scenes per section
    by_sec_word = defaultdict(dict)
    for sec, ch, sc, kind, key, s in hits:
        if kind == "build":
            by_sec_word[(sec.number, key)].setdefault((ch.path.stem, sc.id), (ch, sc, s))
    for (num, word), scenes in sorted(by_sec_word.items()):
        sec = next(x for x in sections if x.number == num)
        if len(scenes) > cap_build and in_scope(sec) and any(not locked(ch) for ch, _, _ in scenes.values()):
            fails.append(f"{num} · build word \"{word}\" in {len(scenes)} scenes (cap {cap_build} a section): "
                         + "; ".join(f"`{ch.path.stem}/{sc.id}`: {s[:110]}" for ch, sc, s in scenes.values()))
    # intro formula and rounded ages: per chapter
    for kind, cap in (("intro", cap_intro), ("age", cap_age)):
        by_ch, owner = defaultdict(list), {}
        for sec, ch, sc, k, key, s in hits:
            if k == kind:
                by_ch[ch.path.stem].append((sc, s))
                owner[ch.path.stem] = (sec, ch)
        for stem, xs in by_ch.items():
            sec, ch = owner[stem]
            if len(xs) > cap and in_scope(sec) and not locked(ch):
                label = "introductions \"… was a … man/woman\"" if kind == "intro" else "rounded ages"
                fails.append(f"{sec.number} · `{ch.path.stem}`: {len(xs)} {label} (cap {cap} a chapter): "
                             + "; ".join(f"`{sc.id}`: {s[:110]}" for sc, s in xs))
    secs = sorted({sec.number for sec, _, _ in rows})
    print("# Walk-on introductions\n")
    print(f"{len(rows)} drafted scenes in {', '.join(secs)}; caps from `manuscript/style/walkons.toml`. "
          "Locked chapters are listed and never fail on their own.\n")
    print(f"## Over the caps{' in ' + ', '.join(sorted(scope)) if scope else ''}: {len(fails)}\n")
    for f in fails:
        print(f"- {f}")
    if not fails:
        print("None.")
    print("\n## Build words across the book (watch)\n")
    words = defaultdict(list)
    for sec, ch, sc, kind, key, s in hits:
        if kind == "build" and (ch.path.stem, sc.id) not in [(c.path.stem, x.id) for c, x, _ in words[key]]:
            words[key].append((ch, sc, sec.number))
    if not words:
        print("None.")
    for w, xs in sorted(words.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        print(f"- **{w}** ({len(xs)}): " + ", ".join(f"{n} `{c.path.stem}/{x.id}`" for c, x, n in xs))
    counts = defaultdict(lambda: defaultdict(int))
    for sec, ch, sc, kind, key, s in hits:
        counts[kind][ch.path.stem] += 1
    print("\n## Introduction formula and rounded ages by chapter\n")
    for kind in ("intro", "age"):
        row = ", ".join(f"{c} {n}" for c, n in sorted(counts[kind].items()))
        print(f"- {kind}: {row or 'none'}")
    print("\n## Every hit, in reading order\n")
    for sec, ch, sc, kind, key, s in hits:
        print(f"- {sec.number} `{ch.path.stem}/{sc.id}` · {kind} · {key}: {s[:160]}")
    return 1 if fails else 0


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.exit(main())
