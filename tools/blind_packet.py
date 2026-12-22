#!/usr/bin/env python3
"""Build the packets for Pass B, the two blind readers (manuscript/review/blind-reader.md).

    python3 tools/blind_packet.py 25 --mode continuity --out /tmp/b1
    python3 tools/blind_packet.py 25 --mode reader --out /tmp/b2
    python3 tools/blind_packet.py I-3 --mode reader --out /tmp/b2
    python3 tools/blind_packet.py --section 1.1.5 --out /tmp/b2-section

Everything a reviewer reads is reader-edition prose or the reader memory in
manuscript/review/memory/ (summaries of locked sections, and the ledger), which is
written from locked reader-edition prose only. No brief, canon, record, research or
note ever goes into a packet. The scene records of the chapter under review are read
here, to choose the recalled scenes, and are never written out.

B1, continuity (`--mode continuity`), writes:
- memory.md: the summaries of every section before the recent text, then the ledger;
- recent.md: the previous section, any interchapter after it, and the current
  section up to the chapter, in full;
- recalled.md: up to RECALL_MAX earlier scenes, verbatim, chosen from the chapter's
  records: first the scene that planted each thread the chapter pays off, then the
  scenes that share the most people with it (rare people count for more);
- chapter.md: the chapter.

B2, natural memory (`--mode reader`), writes:
- memory.md: the summaries of every section before the window (no ledger);
- recent.md: the last WINDOW chapters before this one, with any interchapter among
  them or just before the first;
- chapter.md: the chapter.

`--section` builds B2 for a whole section (PROCEDURE.md, Stage 5): memory.md for
everything before it, and section.md, the section in full.

The prompts for both readers are in manuscript/review/blind-reader.md.

The unit to review is a reader's chapter number, or an interchapter by its number
(I-3). The script stops if a section that the packet must summarise has no summary.
"""

import argparse
import math
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import outline  # noqa: E402

ROOT = outline.ROOT
MEMORY = outline.MS / "review" / "memory"
DIGESTS = MEMORY / "digest"
LEDGER = MEMORY / "ledger.md"
WINDOW = 4            # chapters in B2's sliding window
RECALL_MAX = 4        # scenes in B1's recalled.md
RECALL_WORDS = 7_000  # and at most this many words of them
B1_WORDS = 32_000     # sizes above which the script warns: the attention budget
B2_WORDS = 20_000
COMMON_PEOPLE = {"CT-CHRONICLER"}
UBIQUITOUS = 0.35     # a person in more than this share of earlier scenes (the POV) chooses nothing


# ---------------------------------------------------------------- the book as units

class Unit:
    """One chapter as the reader meets it: a numbered chapter or an interchapter."""

    def __init__(self, sec, ch):
        self.sec, self.ch = sec, ch

    @property
    def label(self):
        return self.sec.number if self.sec.is_unnumbered else f"Chapter {self.ch.number}"

    @property
    def has_prose(self):
        return any(s.prose.strip() for s in self.ch.scenes)

    def render(self):
        out = []
        if self.sec.is_coda:
            out.append(f"### {self.sec.meta.get('title', 'Coda')}\n")
        elif self.sec.is_interchapter:
            out.append(f"### {self.ch.meta.get('dateline', '') or self.sec.meta.get('heading', '')}\n")
        else:
            out.append(f"### Chapter {self.ch.number}\n")
            out.append(f"*{self.ch.meta.get('dateline', '')}*\n")
        if self.ch.preamble:
            out.append(self.ch.preamble + "\n")
        first = True
        for s in self.ch.scenes:
            prose = reader_prose(s)
            if not prose:
                continue
            if not first:
                out.append("* * *\n")
            out.append(prose + "\n")
            first = False
        return "\n".join(out)


def reader_prose(scene):
    return re.sub(r"\n?<!--.*?-->\n?", "\n", scene.prose, flags=re.S).strip("\n")


def units(sections):
    return [Unit(sec, ch) for sec in sections if not sec.planned for ch in sec.chapters]


def find_unit(us, key):
    for i, u in enumerate(us):
        if (u.sec.is_unnumbered and u.sec.number == key) or (not u.sec.is_unnumbered and str(u.ch.number) == key):
            return i
    raise SystemExit(f"no unit {key!r} in the book (a chapter number, or I-n for an interchapter)")


def words(text):
    return len(text.split())


# ---------------------------------------------------------------- reader memory

def digest_path(sec):
    return DIGESTS / f"{sec.dir.name}.md"


def rel(p):
    try:
        return p.relative_to(ROOT)
    except ValueError:
        return p


def memory_text(sections_before, with_ledger):
    """The summaries of sections_before, in reading order, then (optionally) the ledger."""
    missing = [s for s in sections_before if not digest_path(s).exists()]
    if missing:
        names = ", ".join(f"{s.number} ({rel(digest_path(s))})" for s in missing)
        raise SystemExit(f"no reader summary for {names}: write it at the section's lock (PROCEDURE.md, Stage 6)")
    parts = ["# What the reader remembers\n",
             "Summaries of the earlier parts of the book, written from its pages only.\n"]
    for s in sections_before:
        parts.append(strip_front(digest_path(s).read_text(encoding="utf-8")).strip() + "\n")
    if with_ledger:
        if not LEDGER.exists():
            raise SystemExit(f"no ledger at {rel(LEDGER)}")
        parts.append(strip_front(LEDGER.read_text(encoding="utf-8")).strip() + "\n")
    return "\n".join(parts)


def strip_front(text):
    """Drop a leading HTML comment (the file's own maintenance note); the reviewer never sees it."""
    return re.sub(r"\A\s*<!--.*?-->\s*", "", text, flags=re.S)


def ledger_through():
    if not LEDGER.exists():
        return None
    m = re.search(r"through:\s*(\S+)", LEDGER.read_text(encoding="utf-8")[:600])
    return m.group(1).rstrip(" -") if m else None


def sections_of(us):
    seen, out = set(), []
    for u in us:
        if u.sec.slug not in seen:
            seen.add(u.sec.slug)
            out.append(u.sec)
    return out


# ---------------------------------------------------------------- recall (B1)

def people(scene):
    ids = []
    for e in scene.present() + scene.mentioned():
        m = re.match(r"(CT-[A-Z0-9-]+)", e.strip())
        if m and m.group(1) not in COMMON_PEOPLE:
            ids.append(m.group(1))
    return set(ids)


def recall(sections, before_scenes, target_scenes, exclude):
    """Earlier scenes (with prose, before the recent text) for the chapter's threads and people."""
    pool = [s for s in before_scenes if s.prose.strip() and id(s) not in exclude]
    chosen, why = [], {}
    idx = outline.threads_index(sections)
    for t in target_scenes:
        for th in t.pays_off():
            plant = idx.get(th, [None, []])[0]
            if plant is not None and plant in pool and plant not in chosen:
                chosen.append(plant)
                why[id(plant)] = f"plants `{th}`"
    freq = Counter(p for s in before_scenes for p in people(s))
    n = max(1, sum(1 for s in before_scenes if s.prose.strip()))
    want = set().union(*(people(t) for t in target_scenes)) if target_scenes else set()
    want = {p for p in want if freq[p] <= UBIQUITOUS * n}
    scored = []
    for s in pool:
        if s in chosen:
            continue
        shared = people(s) & want
        if shared:
            score = sum(1 / math.log(2 + freq[p]) for p in shared)
            scored.append((score, s, shared))
    scored.sort(key=lambda x: -x[0])
    for score, s, shared in scored:
        chosen.append(s)
        why[id(s)] = "people: " + ", ".join(sorted(shared))
    out, total = [], 0
    for s in chosen:
        w = words(reader_prose(s))
        if len(out) >= RECALL_MAX or (out and total + w > RECALL_WORDS):
            continue
        out.append(s)
        total += w
    order = {id(s): i for i, s in enumerate(outline.all_scenes(sections))}
    out.sort(key=lambda s: order[id(s)])
    return out, why


def recalled_text(scenes, us):
    where = {id(s): u for u in us for s in u.ch.scenes}
    parts = ["# Earlier scenes\n",
             "Scenes from earlier in the book, as printed, for checking the new chapter against them.\n"]
    for s in scenes:
        u = where[id(s)]
        parts.append(f"## From {u.label}\n")
        parts.append(reader_prose(s) + "\n")
    return "\n".join(parts)


# ---------------------------------------------------------------- packets

def write(out, files):
    out.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (out / name).write_text(text, encoding="utf-8")
    sizes = {n: words(t) for n, t in files.items()}
    for n, w in sizes.items():
        print(f"{out}/{n}: {w:,} words")
    return sum(sizes.values())


def continuity(sections, us, i):
    target = us[i]
    before = [u for u in us[:i] if u.has_prose]
    numbered = [s for s in sections_of(before) if not s.is_unnumbered]
    cur = target.sec
    prev = [s for s in numbered if s is not cur]
    start_sec = prev[-1] if prev else (before[0].sec if before else cur)
    k = next((j for j, u in enumerate(before) if u.sec is start_sec), len(before))
    recent_units, older = before[k:], before[:k]
    exclude = {id(s) for u in recent_units for s in u.ch.scenes}
    rec, why = recall(sections, [s for u in older for s in u.ch.scenes], target.ch.scenes, exclude)
    files = {
        "memory.md": memory_text(sections_of(older), with_ledger=True),
        "recent.md": "# The recent text\n\n" + "\n".join(u.render() for u in recent_units),
        "recalled.md": recalled_text(rec, us),
        "chapter.md": target.render(),
    }
    return files, rec, why


def reader(sections, us, i, window=WINDOW):
    target = us[i]
    before = [u for u in us[:i] if u.has_prose]
    k, count = len(before), 0
    while k > 0 and count < window:
        k -= 1
        if not before[k].sec.is_unnumbered:
            count += 1
    while k > 0 and before[k - 1].sec.is_unnumbered:
        k -= 1
    recent_units, older = before[k:], before[:k]
    # A section the window cuts is summarised whole: the reader half-remembers its first chapters.
    behind = sections_of(older)
    files = {
        "memory.md": memory_text(behind, with_ledger=False),
        "recent.md": "# The last chapters\n\n" + "\n".join(u.render() for u in recent_units),
        "chapter.md": target.render(),
    }
    return files


def whole_section(sections, us, key):
    sec = next((s for s in sections if s.number == key or s.slug == key), None)
    if sec is None or sec.planned:
        raise SystemExit(f"no written section {key!r}")
    mine = [u for u in us if u.sec is sec]
    first = us.index(mine[0])
    older = [u for u in us[:first] if u.has_prose]
    return {
        "memory.md": memory_text(sections_of(older), with_ledger=False),
        "section.md": "\n".join(u.render() for u in mine),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("unit", nargs="?", help="the reader's chapter number, or I-n for an interchapter")
    ap.add_argument("--mode", choices=["continuity", "reader"], default="continuity")
    ap.add_argument("--section", help="B2 over a whole section (Stage 5): its number or slug")
    ap.add_argument("--window", type=int, default=WINDOW, help="B2's chapters before this one")
    ap.add_argument("--out", default="passb", help="folder for the packet")
    ap.add_argument("--explain", action="store_true", help="say why each recalled scene was chosen (for the drafter, never the reviewer)")
    args = ap.parse_args(argv)
    _, sections, _ = outline.load_book()
    us = units(sections)
    out = pathlib.Path(args.out)
    if args.section:
        total = write(out, whole_section(sections, us, args.section))
        limit = B2_WORDS + 10_000
    elif args.unit is None:
        ap.error("give a chapter number, I-n, or --section")
    else:
        i = find_unit(us, args.unit)
        if args.mode == "continuity":
            files, rec, why = continuity(sections, us, i)
            total = write(out, files)
            limit = B1_WORDS
            if args.explain:
                for s in rec:
                    print(f"  recalled {s.ref}: {why[id(s)]}")
            thr = ledger_through()
            if thr is None:
                print("warning: the ledger says nothing about how far it runs (a 'through:' line)", file=sys.stderr)
        else:
            total = write(out, reader(sections, us, i, args.window))
            limit = B2_WORDS
    print(f"total {total:,} words")
    if total > limit:
        print(f"warning: above {limit:,} words, the size where close reading starts to slip", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
