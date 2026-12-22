#!/usr/bin/env python3
"""Diagnostic reading aids for drafted prose (manuscript/PROCEDURE.md, Stages 4 and 5). Never a gate.

  python3 tools/prose_audit.py openers --section SLUG [--chapter SLUG]
      Each paragraph's first sentence beside the last sentence before it, so a reviewer can judge
      whether the opener hangs on what came before or stands alone and announces its paragraph
      (the opener rule, from claude/prose-quality-pivot-findings.md). Scene starts are marked.

  python3 tools/prose_audit.py tics [--section SLUG ...]
      Across every drafted section (or the ones named): the watch words of
      manuscript/style/tics.toml per 1,000 words, by section and voice; four-word phrases that
      recur in more than one scene; and the short closing sentences that end paragraphs, the
      house "stingers". House formulas show only across sections, so run it over all of them.

  python3 tools/prose_audit.py naming [--section SLUG ...]
      The naming rule of manuscript/review/blind-reader.md, taken off the blind reader: every
      "the boy" in the narration of an Elias scene that starts after 1841 (the march to Paso del
      Norte), with dialogue in quotation marks left out. The phrase may mean another boy (Pablo,
      Hikozō) or report what someone else said; the drafter reads each line and decides.

Standard library only; reads the manuscript through tools/outline.py.
"""
import argparse
import re
import signal
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outline  # noqa: E402

TICS = outline.MS / "style" / "tics.toml"
WORD = re.compile(r"[A-Za-zÀ-ÿʻ'’-]+")
SENT = re.compile(r"(?<=[.!?])[\"”’)]*\s+(?=[\"“‘(]?[A-Z0-9ʻ])")
STOP = set("""a an the and or but of to in on at by for with from as is was were be been it its he she
they them his her their this that these those there then than so not no had has have i you we
which who whom what when where while into out up down over under one two""".split())


def paragraphs(prose):
    out = []
    for block in re.split(r"\n\s*\n", prose.strip()):
        b = " ".join(l.strip() for l in block.splitlines()).strip()
        if b and not b.startswith(">"):
            out.append(b)
    return out


def sentences(par):
    return [s.strip() for s in SENT.split(par) if s.strip()]


def drafted(sections, names):
    secs = [s for s in sections if not s.planned and (not names or s.slug in names or s.number in names)]
    return [(sec, ch, sc) for sec in secs for ch in sec.chapters for sc in ch.scenes if sc.prose.strip()]


def cmd_openers(sections, section, chapter):
    rows = [(sec, ch, sc) for sec, ch, sc in drafted(sections, [section]) if not chapter or ch.slug == chapter]
    if not rows:
        print("No drafted prose there.")
        return
    print(f"# Paragraph openers: {section}\n")
    print("Each opener beside the sentence before it. Judge: does it hang on, or stand alone and announce?\n")
    last = ""
    for sec, ch, sc in rows:
        print(f"## {ch.slug} / {sc.id} ({sc.voice})\n")
        for i, par in enumerate(paragraphs(sc.prose)):
            ss = sentences(par)
            first = ss[0] if ss else par
            if i == 0:
                print(f"- **scene opens** ↳ {first}")
            else:
                print(f"- …{last[-140:]}\n  ↳ {first}")
            last = ss[-1] if ss else par
        print()


def cmd_tics(sections, names):
    rows = drafted(sections, names)
    if not rows:
        print("No drafted prose.")
        return
    watch = []
    if TICS.exists():
        watch = tomllib.loads(TICS.read_text(encoding="utf-8")).get("watch", [])
    words_by = Counter()
    hits = defaultdict(Counter)
    grams = defaultdict(set)
    gram_n = Counter()
    stingers = []
    for sec, ch, sc in rows:
        key = (sec.number, sc.voice)
        text = sc.prose
        toks = [w.lower().strip("'’") for w in WORD.findall(text)]
        words_by[key] += len(toks)
        for w in watch:
            pat = re.compile(rf"\b{w['pattern']}\b", re.I)
            hits[key][w["name"]] += len(pat.findall(text))
        for i in range(len(toks) - 3):
            g = tuple(toks[i:i + 4])
            if sum(t in STOP for t in g) >= 3:
                continue
            grams[g].add(f"{sec.number}/{ch.slug}/{sc.id}")
            gram_n[g] += 1
        for par in paragraphs(text):
            ss = sentences(par)
            if len(ss) > 1 and len(WORD.findall(ss[-1])) <= 7:
                stingers.append((f"{sec.number}/{ch.slug}/{sc.id}", ss[-1]))
    secs = sorted({k[0] for k in words_by})
    print("# Cross-section tics\n")
    print(f"{sum(words_by.values()):,} words in {len(rows)} scenes across {', '.join(secs)}.\n")
    if watch:
        print("## Watch words per 1,000 words\n")
        print("| Section | Voice | Words | " + " | ".join(w["name"] for w in watch) + " |")
        print("|---|---|---|" + "---|" * len(watch))
        for key in sorted(words_by):
            n = words_by[key]
            cells = [f"{1000 * hits[key][w['name']] / n:.1f}" if n else "0" for w in watch]
            print(f"| {key[0]} | {key[1]} | {n:,} | " + " | ".join(cells) + " |")
        print()
    rep = sorted(((g, s) for g, s in grams.items() if len(s) > 1), key=lambda x: (-len(x[1]), -gram_n[x[0]]))
    print("## Four-word phrases in more than one scene\n")
    if not rep:
        print("None.\n")
    for g, s in rep[:40]:
        print(f"- \"{' '.join(g)}\": {gram_n[g]} times in {len(s)} scenes ({', '.join(sorted(s)[:6])}{'…' if len(s) > 6 else ''})")
    print()
    print(f"## Short closing sentences (seven words or fewer): {len(stingers)}\n")
    ends = Counter(s.lower().split()[-1].strip('.,;!?"”’') for _, s in stingers)
    print("Most frequent last words: " + ", ".join(f"{w} ({n})" for w, n in ends.most_common(10)) + "\n")
    for where, s in stingers[:60]:
        print(f"- `{where}`: {s}")


QUOTED = re.compile(r"“[^”]*”|\"[^\"]*\"")
THE_BOY = re.compile(r"\b[Tt]he boy\b")


def cmd_naming(sections, names):
    hits = 0
    for sec, ch, sc in drafted(sections, names):
        if sc.voice != "elias":
            continue
        start, _ = outline.parse_when(sc.when_raw)
        if start[0] < 1842:
            continue
        for par in paragraphs(re.sub(r"<!--.*?-->", " ", sc.prose, flags=re.S)):
            narration = QUOTED.sub(" … ", par)
            for sent in sentences(narration):
                if THE_BOY.search(sent):
                    hits += 1
                    print(f"{sec.number} {ch.slug}/{sc.id} [{sc.status}]: {sent}")
    print(f"{hits} line(s) to read: \"the boy\" in Elias's narration after 1841 must not mean Elias.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("openers")
    o.add_argument("--section", required=True)
    o.add_argument("--chapter")
    t = sub.add_parser("tics")
    t.add_argument("--section", action="append", default=[])
    n = sub.add_parser("naming")
    n.add_argument("--section", action="append", default=[])
    args = ap.parse_args(argv)
    structure, sections, findings = outline.load_book()
    if args.cmd == "openers":
        cmd_openers(sections, args.section, args.chapter)
    elif args.cmd == "naming":
        cmd_naming(sections, args.section)
    else:
        cmd_tics(sections, args.section)


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    main()
