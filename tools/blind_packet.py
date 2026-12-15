#!/usr/bin/env python3
"""Build the packet for Pass B, the blind reader (manuscript/review/blind-reader.md).

    python3 tools/blind_packet.py 8 --out /tmp/passb

renders the reader edition of the whole book and writes two files:

- text-so-far.md: everything the reader has read before chapter 8, in reading order;
- chapter.md: chapter 8 itself.

Chapter numbers are the reader's (the reader edition's "### Chapter N"). Planned
chapters render as empty headings and are dropped from text-so-far.md.

Above WORD_LIMIT words of text so far, the packet rule of PROCEDURE.md, Stage 4
changes (the previous and current sections in full, plus a name index for the
rest); the script then says so and stops, because the index is not built yet.
"""

import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORD_LIMIT = 60_000
CHAPTER = re.compile(r"^### Chapter (\d+)\s*$", re.M)


def split_reader_edition(text, number):
    """Return (text_so_far, chapter) for chapter `number` of a reader edition."""
    heads = [(int(m.group(1)), m.start(), m.end()) for m in CHAPTER.finditer(text)]
    target = [h for h in heads if h[0] == number]
    if not target:
        raise ValueError(f"no chapter {number} in the reader edition")
    _, start, _ = target[0]
    later = [h for h in heads if h[1] > start]
    stop = later[0][1] if later else len(text)
    # A higher heading (a new Part or Book) between this chapter and the next ends it too.
    nxt = re.compile(r"^#{1,2} ", re.M).search(text, start + 1, stop)
    if nxt:
        stop = nxt.start()
    chapter = text[start:stop].strip() + "\n"
    before = text[:start]
    # Drop planned chapters: a chapter heading followed only by its dateline or nothing.
    kept, pos = [], 0
    marks = [m for m in CHAPTER.finditer(before)]
    for i, m in enumerate(marks):
        kept.append(before[pos:m.start()])
        end = marks[i + 1].start() if i + 1 < len(marks) else len(before)
        block = before[m.start():end]
        body = re.sub(r"^#.*$|^\*[^\n]*\*\s*$", "", block, flags=re.M).strip()
        if body:
            kept.append(block)
        pos = end
    kept.append(before[pos:])
    so_far = re.sub(r"\n{3,}", "\n\n", "".join(kept)).strip() + "\n"
    return so_far, chapter


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("chapter", type=int, help="the reader's chapter number to review")
    ap.add_argument("--out", default="passb", help="folder for the two files")
    args = ap.parse_args(argv)
    text = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "outline.py"), "render", "--edition", "reader"],
        capture_output=True, text=True, check=True, cwd=ROOT).stdout
    so_far, chapter = split_reader_edition(text, args.chapter)
    words = len(so_far.split())
    if words > WORD_LIMIT:
        print(f"text so far is {words:,} words, above {WORD_LIMIT:,}: PROCEDURE.md, Stage 4 now "
              "calls for the previous and current sections in full plus a name index, "
              "which is not built yet.", file=sys.stderr)
        return 2
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "text-so-far.md").write_text(so_far, encoding="utf-8")
    (out / "chapter.md").write_text(chapter, encoding="utf-8")
    print(f"{out}/text-so-far.md: {words:,} words; {out}/chapter.md: {len(chapter.split()):,} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
