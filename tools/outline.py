#!/usr/bin/env python3
"""Read the manuscript (manuscript/) and print its outline, reports and editions, or check it.

The scene records are the outline: every scene opens with a § line and a record, and an
unwritten scene is a record with no prose under it (a stub). See manuscript/AGENTS.md.

Usage:
  python3 tools/outline.py check                       # exit 1 on any error
  python3 tools/outline.py outline [--level LEVEL] [--section SLUG]
        LEVEL: book | movement | section | chapter | scene (default: chapter)
  python3 tools/outline.py report [--section SLUG]     # progress, POV share, findings
  python3 tools/outline.py prune [--section SLUG]      # reveals and turns side by side
  python3 tools/outline.py timeline [--section SLUG]   # scenes in story time, by voice
  python3 tools/outline.py characters [CT-ID ...]      # where each person is, and their age
  python3 tools/outline.py threads [--section SLUG]    # long-arc threads: open, and paid off where
  python3 tools/outline.py affected CR-ID [...]         # chapters whose canon lists a CR or its amendments
  python3 tools/outline.py render [--edition reader|review] [--section SLUG]

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
REGISTRY = ROOT / "book-agent" / "revision" / "character_registry.json"
FACTS = ROOT / "book-agent" / "revision" / "canon_facts.toml"
REGISTER = ROOT / "book-agent" / "revision" / "change_requests.json"

STATUSES = ["stub", "drafted", "reviewed", "locked"]
REVEAL_CATEGORIES = ["food", "culture", "technology", "architecture", "science", "economy",
                     "institutions", "alternate history", "character"]
REQUIRED = ["where", "present", "turn", "synopsis", "reveals", "status"]
OPTIONAL = ["mentioned", "cites", "kind", "flashback", "target", "note", "plants", "pays-off",
            "build", "unsaid", "weight"]
KINDS = ["main", "vignette", "bridge"]
# manuscript/PROCEDURE.md, Stage 2: a stub carries its build, its unsaid line and its weight;
# its chapter carries the mode (front matter).
STUB_FIELDS = ["build", "unsaid", "weight"]
# A section folder's working files (manuscript/PROCEDURE.md): never chapters.
WORKING_FILES = {"notes.md", "brief.md", "research.md", "outline.md"}
WEIGHTS = ["set-piece", "scene", "bridge"]
MODES = ["pov", "chronicler", "mixed"]
TURN_WORDS = 25  # house style: one shift in about 15-22 words; warn above this
THREAD_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SCENE_LINE = re.compile(r"^§ ([a-z0-9]+(?:-[a-z0-9]+)*) · ([a-z0-9-]+) · (\S+)$")
WORD = re.compile(r"[A-Za-zÀ-ÿĀ-žʻ'’-]+")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
ROMAN = ["I", "II", "III", "IV", "V", "VI"]


# ---------------------------------------------------------------- dates

def _point(s: str):
    if s == "?":
        return None
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", s)
    if not m:
        raise ValueError(f"bad date {s!r}")
    y, mo, d = (int(x) if x else None for x in m.groups())
    if mo is not None and not 1 <= mo <= 12 or d is not None and not 1 <= d <= 31:
        raise ValueError(f"bad date {s!r}")
    return (y, mo, d)


def parse_when(s: str):
    """'1846-06-24', '1835', '1841-06/1841-08', '1837/?' -> (start, end); end None if open."""
    a, _, b = s.partition("/")
    start = _point(a)
    if start is None:
        raise ValueError(f"a scene's time must have a start: {s!r}")
    end = _point(b) if b else start
    if end is not None and _key(end, last=True) < _key(start):
        raise ValueError(f"ends before it starts: {s!r}")
    return start, end


def _key(p, last=False):
    y, m, d = p
    return (y, m if m is not None else (12 if last else 1), d if d is not None else (31 if last else 1))


def fmt_point(p):
    if p is None:
        return "onward"
    y, m, d = p
    if d:
        return f"{d} {MONTHS[m - 1]} {y}"
    if m:
        return f"{MONTHS[m - 1]} {y}"
    return str(y)


def fmt_when(start, end):
    if end == start:
        return fmt_point(start)
    if end is None:
        return f"{fmt_point(start)} onward"
    if start[0] == end[0] and start[1] and end[1] and not start[2] and not end[2]:
        return f"{MONTHS[start[1] - 1]}–{MONTHS[end[1] - 1]} {start[0]}"
    return f"{fmt_point(start)}–{fmt_point(end)}"


# ---------------------------------------------------------------- model

WALKON_TAG = re.compile(r"^(?P<name>.*?)\s*\((?P<tag>[^()]+)\)\s*$")
WALKONS = MS / "style" / "walkons.toml"


def split_entries(text):
    """Split a record list on commas outside parentheses, so a walk-on's tag may hold commas."""
    out, depth, cur = [], 0, []
    for c in text:
        depth += (c == "(") - (c == ")" and depth > 0)
        if c == "," and depth == 0:
            out.append("".join(cur))
            cur = []
        else:
            cur.append(c)
    out.append("".join(cur))
    return [p.strip() for p in out if p.strip()]

@dataclass
class Scene:
    id: str
    voice: str
    when_raw: str
    record: dict
    prose: str
    line: int
    chapter: "Chapter" = None
    start: tuple | None = None
    end: tuple | None = None

    @property
    def words(self) -> int:
        return count_words(self.prose)

    @property
    def status(self) -> str:
        return self.record.get("status", "")

    def present(self):
        return split_entries(self.record.get("present", ""))

    def mentioned(self):
        return split_entries(self.record.get("mentioned", ""))

    def walkons(self):
        """The walk-on register: (name, tag) for each `present` entry that ends in its one particular in parentheses."""
        out = []
        for p in self.present():
            m = WALKON_TAG.match(p)
            if m and not p.startswith("CT-"):
                out.append((m["name"].strip(), m["tag"].strip()))
        return out

    @property
    def kind(self):
        return self.record.get("kind", "main")

    def plants(self):
        return [p.strip() for p in self.record.get("plants", "").split(",") if p.strip()]

    def pays_off(self):
        return [p.strip() for p in self.record.get("pays-off", "").split(",") if p.strip()]

    @property
    def ref(self):
        return f"{self.chapter.section.number}/{self.chapter.slug}/{self.id}"

    def reveal(self):
        cat, _, text = self.record.get("reveals", "").partition(":")
        return cat.strip(), text.strip()


@dataclass
class Chapter:
    slug: str
    path: Path
    meta: dict
    preamble: str
    scenes: list
    section: "Section" = None
    number: int = 0

    @property
    def status(self):
        st = [s.status for s in self.scenes if s.status in STATUSES]
        return min(st, key=STATUSES.index) if st else "stub"


@dataclass
class Section:
    slug: str
    meta: dict
    chapters: list
    number: str = ""
    book: dict = field(default_factory=dict)
    movement: dict = field(default_factory=dict)
    start: tuple | None = None
    end: tuple | None = None
    dir: Path | None = None
    folder: str = ""  # the canonical folder path under manuscript/, from the layout rule

    @property
    def toml_path(self):
        d = self.dir if self.dir is not None else MS / self.folder
        try:
            return str(d.relative_to(ROOT) / "section.toml")
        except ValueError:
            return str(d / "section.toml")

    @property
    def kind(self):
        return self.meta.get("kind", "section")

    @property
    def is_interchapter(self):
        return self.kind == "interchapter"

    @property
    def is_coda(self):
        return self.kind == "coda"

    @property
    def is_unnumbered(self):
        """Interchapters and the coda: units of their own that take no section or chapter number."""
        return self.kind in ("interchapter", "coda")

    @property
    def planned(self):
        """Planned: in the skeleton, with no chapter files yet."""
        return not self.meta.get("chapters")

    def voices(self):
        return list(self.meta.get("voices", []))

    @property
    def label(self):
        if self.is_interchapter:
            return f"{self.number} {self.meta.get('title', '')}, {self.meta.get('heading', '')}"
        return f"{self.number} {self.meta.get('title', '')}"


def count_words(text: str) -> int:
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    return len(WORD.findall(text.replace("*", "")))


def parse_record(lines, path, start_line, findings):
    rec, key = {}, None
    for i, raw in enumerate(lines):
        if raw[:1] in (" ", "\t") and key:
            rec[key] += " " + raw.strip()
            continue
        m = re.match(r"([a-z]+(?:-[a-z]+)*):\s*(.*)$", raw)
        if not m:
            findings.append(("error", f"{path}:{start_line + i}", f"record line not 'key: value': {raw!r}"))
            continue
        key, val = m.groups()
        if key in rec:
            findings.append(("error", f"{path}:{start_line + i}", f"field '{key}' given twice"))
        rec[key] = val.strip()
    return rec


def parse_chapter(path: Path, findings: list) -> Chapter:
    text = path.read_text(encoding="utf-8")
    meta = {}
    m = re.match(r"\+\+\+\n(.*?)\n\+\+\+\n", text, re.S)
    body_offset = 0
    if m:
        try:
            meta = tomllib.loads(m.group(1))
        except tomllib.TOMLDecodeError as e:
            findings.append(("error", str(path), f"front matter: {e}"))
        body_offset = m.group(0).count("\n")
        text = text[m.end():]
    else:
        findings.append(("error", str(path), "no front matter (+++ … +++)"))
    lines = text.split("\n")
    scenes, preamble, i = [], [], 0
    cur = None
    while i < len(lines):
        ln = lines[i]
        lineno = body_offset + i + 1
        if ln.startswith("§"):
            sm = SCENE_LINE.match(ln.rstrip())
            if not sm:
                findings.append(("error", f"{path}:{lineno}", f"bad § line: {ln!r} (want '§ slug · voice · when')"))
                i += 1
                continue
            rec_lines = []
            if i + 1 < len(lines) and lines[i + 1].strip() == "<!--":
                j = i + 2
                while j < len(lines) and lines[j].strip() != "-->":
                    rec_lines.append(lines[j])
                    j += 1
                if j == len(lines):
                    findings.append(("error", f"{path}:{lineno}", "record not closed with -->"))
                rec = parse_record(rec_lines, path, body_offset + i + 3, findings)
                i = j + 1
            else:
                findings.append(("error", f"{path}:{lineno}", "§ line not followed by a record (<!-- … -->)"))
                rec = {}
                i += 1
            cur = Scene(sm.group(1), sm.group(2), sm.group(3), rec, "", lineno)
            scenes.append(cur)
            continue
        if cur is None:
            preamble.append(ln)
        else:
            cur.prose += ln + "\n"
        i += 1
    for s in scenes:
        s.prose = s.prose.strip("\n")
    return Chapter(path.stem, path, meta, "\n".join(preamble).strip("\n"), scenes)


def load_toml(path: Path, findings: list) -> dict:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        findings.append(("error", str(path), "missing"))
    except tomllib.TOMLDecodeError as e:
        findings.append(("error", str(path), str(e)))
    return {}


def load_voices(ms: Path) -> dict:
    out = {}
    for p in sorted((ms / "style" / "voices").glob("*.toml")):
        out[p.stem] = tomllib.loads(p.read_text(encoding="utf-8"))
    return out


@dataclass
class Pin:
    """Where a person has to be (at) or cannot be (not_at) during a window, fixed by canon or a source."""
    person: str
    when_raw: str
    at: list
    not_at: list
    source: str
    note: str
    n: int
    start: tuple | None = None
    end: tuple | None = None

    def describe(self):
        place = ("at " + " or ".join(self.at)) if self.at else ("not at " + " or ".join(self.not_at))
        return f"{place} ({self.source})"

    def breaks(self, where: str) -> bool:
        w = where.lower()
        if self.at and not any(a.lower() in w for a in self.at):
            return True
        return any(x.lower() in w for x in self.not_at)


def load_pins(ms: Path, findings: list) -> list:
    path = ms / "whereabouts.toml"
    if not path.exists():
        return []
    where = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    pins = []
    for n, d in enumerate(load_toml(path, findings).get("pin", []), 1):
        tag = f"{where} pin {n}"
        pin = Pin(d.get("person", ""), d.get("when", ""), list(d.get("at", [])), list(d.get("not_at", [])),
                  d.get("source", ""), d.get("note", ""), n)
        for k in ("person", "when", "source"):
            if not d.get(k):
                findings.append(("error", tag, f"pin has no '{k}'"))
        if bool(pin.at) == bool(pin.not_at):
            findings.append(("error", tag, "a pin gives either 'at' or 'not_at', not both or neither"))
        try:
            pin.start, pin.end = parse_when(pin.when_raw)
        except ValueError as e:
            findings.append(("error", tag, str(e)))
            continue
        pins.append(pin)
    return pins


def load_cast(ms: Path, findings: list) -> dict:
    """CR-107's cast rules (manuscript/cast.toml): core POVs, the Five and their exception, interchapter caps."""
    path = ms / "cast.toml"
    if not path.exists():
        return {}
    data = load_toml(path, findings)
    for x in data.get("five", {}).get("exception", []):
        try:
            x["_span"] = parse_when(x.get("when", ""))
        except ValueError as e:
            findings.append(("error", "manuscript/cast.toml", str(e)))
    for c in data.get("core", []):
        if c.get("until"):
            try:
                c["_until"] = parse_when(c["until"])[1]
            except ValueError as e:
                findings.append(("error", "manuscript/cast.toml", str(e)))
    return data


# ---------------------------------------------------------------- layout
#
# Folders follow reading order (author, 15 December 2026): manuscript/<book>/<movement>/<section>/,
# e.g. manuscript/1-founding/1.1-road-west/1.1.2-monterey-split-keys/07-monterey.md. A section's
# folder is "<number>-<slug>"; an interchapter's is "<number of the section it follows><a, b…>-I<n>-<slug>";
# the coda keeps its slug. Chapter files carry the reader's chapter number ("07-monterey.md"); an
# interchapter's or the coda's file keeps its slug. The slug stays the unit's identity in
# structure.toml; numbers change when units move, and `outline.py layout --apply` renames the folders
# and files to match (git mv). Folders are found by the slug at the end of their name, so a folder
# that is out of date still loads, with a warning.

PREFIX = re.compile(r"^(?:\d+(?:\.\d+)*[a-z]?-)?(?:I\d+-)?")


def strip_prefix(name: str) -> str:
    return PREFIX.sub("", name, count=1)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def section_dirs(ms: Path) -> dict:
    """Every folder under manuscript/ holding a section.toml, by its slug."""
    found = {}
    for t in sorted(ms.rglob("section.toml")):
        found.setdefault(strip_prefix(t.parent.name), []).append(t.parent)
    return found


def chapter_file(d: Path, cslug: str):
    exact = d / f"{cslug}.md"
    if exact.exists():
        return exact
    hits = sorted(p for p in d.glob("*.md") if p.stem != cslug and strip_prefix(p.stem) == cslug)
    return hits[0] if hits else None


def layout_plan(structure: dict, sections: list) -> list:
    """(section, canonical folder, {chapter: canonical file name}) for every unit, in reading order."""
    plan, last_section, letter = [], {}, {}
    widths = {}
    for sec in sections:
        if not sec.is_unnumbered:
            key = sec.number.rsplit(".", 1)[0]
            widths[key] = max(widths.get(key, 1), len(sec.number.rsplit(".", 1)[1]))
    for sec in sections:
        bi = sec.number.split(".")[0] if not sec.is_unnumbered else None
        book_i = next(i for i, b in enumerate(structure.get("book", []), 1) if b is sec.book)
        mov_i = next(i for i, m in enumerate(sec.book.get("movement", []), 1) if m is sec.movement)
        book_dir = f"{book_i}-{sec.book.get('folder') or slugify(sec.book.get('id', 'book'))}"
        mov_dir = f"{book_i}.{mov_i}-{sec.movement.get('folder') or slugify(sec.movement.get('id', 'movement'))}"
        mkey = (book_i, mov_i)
        if sec.is_coda:
            name = sec.slug
        elif sec.is_interchapter:
            base = last_section.get(mkey, f"{book_i}.{mov_i}.0")
            n = letter.get(base, 0)
            letter[base] = n + 1
            name = f"{base}{chr(ord('a') + n)}-{sec.number.replace('-', '')}-{sec.slug}"
        else:
            head, tail = sec.number.rsplit(".", 1)
            num = f"{head}.{tail.zfill(widths[head])}"
            last_section[mkey] = num
            name = f"{num}-{sec.slug}"
        files = {}
        width = max(2, len(str(max([c.number for c in sec.chapters] or [0]))))
        for ch in sec.chapters:
            files[ch.slug] = f"{ch.number:0{width}d}-{ch.slug}.md" if ch.number else f"{ch.slug}.md"
        plan.append((sec, f"{book_dir}/{mov_dir}/{name}", files))
    return plan


def load_book(ms: Path = MS):
    """Returns (structure, sections in reading order, findings)."""
    findings = []
    structure = load_toml(ms / "structure.toml", findings)
    sections, placed, inter_no = [], set(), 0
    dirs = section_dirs(ms)
    for bi, book in enumerate(structure.get("book", []), 1):
        chap_no = 0
        for mi, mov in enumerate(book.get("movement", []), 1):
            si = 0
            for slug in mov.get("sections", []):
                if slug in placed:
                    findings.append(("error", "manuscript/structure.toml", f"section '{slug}' listed twice"))
                placed.add(slug)
                hits = dirs.get(slug, [])
                if len(hits) > 1:
                    findings.append(("error", "manuscript/structure.toml",
                                     f"section '{slug}' has {len(hits)} folders: {', '.join(str(h.relative_to(ms)) for h in hits)}"))
                d = hits[0] if hits else ms / "sections" / slug
                meta = load_toml(d / "section.toml", findings)
                if meta.get("kind") == "interchapter":
                    inter_no += 1
                    number = f"I-{inter_no}"
                elif meta.get("kind") == "coda":
                    number = "Coda"
                else:
                    si += 1
                    number = f"{bi}.{mi}.{si}"
                sec = Section(slug, meta, [], number, book, mov, dir=d)
                if meta.get("when"):
                    try:
                        sec.start, sec.end = parse_when(meta["when"])
                    except ValueError as e:
                        findings.append(("error", str(d / "section.toml"), str(e)))
                for cslug in meta.get("chapters", []):
                    p = chapter_file(d, cslug)
                    if p is None:
                        findings.append(("error", str(d / "section.toml"), f"chapter '{cslug}' has no file {cslug}.md"))
                        continue
                    ch = parse_chapter(p, findings)
                    ch.slug = cslug
                    if not sec.is_unnumbered:
                        chap_no += 1
                    ch.section, ch.number = sec, (0 if sec.is_unnumbered else chap_no)
                    for s in ch.scenes:
                        s.chapter = ch
                    sec.chapters.append(ch)
                listed = set(meta.get("chapters", []))
                for p in sorted(d.glob("*.md")):
                    if strip_prefix(p.stem) not in listed and p.stem not in listed and p.name not in WORKING_FILES:
                        findings.append(("error", str(p), "chapter file not listed in section.toml"))
                sections.append(sec)
    for slug, hits in dirs.items():
        if slug not in placed:
            for d in hits:
                findings.append(("warning", str(d), "section folder not placed in structure.toml"))
    for sec, folder, files in layout_plan(structure, sections):
        sec.folder = folder
        if sec.dir is not None and sec.dir.exists() and sec.dir != ms / folder:
            findings.append(("warning", str(sec.dir), f"folder out of order: should be {folder} (outline.py layout --apply)"))
        elif sec.dir is not None and sec.dir.exists():
            for ch in sec.chapters:
                if ch.path.name != files[ch.slug]:
                    findings.append(("warning", str(ch.path), f"file should be named {files[ch.slug]} (outline.py layout --apply)"))
    return structure, sections, findings


# ---------------------------------------------------------------- checks

def check(structure, sections, findings, registry_ids=None, facts=None, voices=None, pins=None, cr_ids=None, cast=None):
    registry_ids = registry_ids if registry_ids is not None else load_registry_ids()
    pins = pins if pins is not None else load_pins(MS, findings)
    cr_ids = cr_ids if cr_ids is not None else load_cr_ids()
    facts = facts if facts is not None else load_facts()
    voices = voices if voices is not None else load_voices(MS)
    out = list(findings)
    E = lambda where, msg: out.append(("error", where, msg))
    W = lambda where, msg: out.append(("warning", where, msg))
    for book in structure.get("book", []):
        if not book.get("synopsis"):
            W("manuscript/structure.toml", f"book '{book.get('id')}' has no synopsis yet")
        for mov in book.get("movement", []):
            if mov.get("sections") and not mov.get("synopsis"):
                W("manuscript/structure.toml", f"movement '{mov.get('id')}' has sections but no synopsis yet")
    places = {}
    for sec in sections:
        sp = sec.toml_path
        needed = ("title", "when", "voices") if sec.planned else ("title", "synopsis", "turn", "chapters")
        for k in needed:
            if not sec.meta.get(k):
                E(sp, f"section.toml has no '{k}'" + (" (a planned section needs title, when and voices)" if sec.planned else ""))
        if sec.kind not in ("section", "interchapter", "coda"):
            E(sp, f"kind '{sec.kind}' is not section, interchapter or coda")
        if sec.is_coda and [v for v in sec.voices() if v != "chronicler"]:
            E(sp, "the coda is the Chronicler's alone")
        if sec.is_interchapter:
            for k in ("heading", "person"):
                if not sec.meta.get(k):
                    E(sp, f"an interchapter needs '{k}' (heading: its place and date; person: its one non-Core POV)")
        seen = {}
        for ch in sec.chapters:
            cp = str(ch.path.relative_to(ROOT)) if ch.path.is_relative_to(ROOT) else str(ch.path)
            for k in ("dateline", "synopsis", "turn"):
                if not ch.meta.get(k):
                    E(cp, f"front matter has no '{k}'")
            for cr in ch.meta.get("canon", []):
                if cr_ids and cr not in cr_ids:
                    E(cp, f"canon: {cr} is not in change_requests.json")
            mode = ch.meta.get("mode", "")
            if mode and mode not in MODES:
                E(cp, f"mode '{mode}' is not one of {', '.join(MODES)}")
            if not mode and any(s.status == "stub" for s in ch.scenes):
                W(cp, "a chapter in stubs needs its mode (pov, chronicler or mixed) and mode_note in front matter (manuscript/PROCEDURE.md)")
            if mode in ("pov", "chronicler"):
                layers = {voices.get(s.voice, {}).get("layer", "pov") for s in ch.scenes}
                want = "chronicler" if mode == "chronicler" else "pov"
                if layers - {want}:
                    W(cp, f"mode is {mode} but the chapter has {', '.join(sorted(layers - {want}))} scenes (use mixed)")
            if ch.preamble and not all(l.startswith(">") or not l.strip() for l in ch.preamble.split("\n")):
                E(cp, "text before the first § line (only an epigraph, as a > quote, may stand there)")
            if not ch.scenes:
                E(cp, "no scenes (every chapter opens with a § line)")
            last_pov = None
            for s in ch.scenes:
                where = f"{cp}:{s.line}"
                if s.id in seen:
                    E(where, f"scene id '{s.id}' already used in {seen[s.id]}")
                seen[s.id] = ch.slug
                if s.voice not in voices:
                    E(where, f"voice '{s.voice}' has no profile in manuscript/style/voices/")
                try:
                    s.start, s.end = parse_when(s.when_raw)
                except ValueError as e:
                    E(where, str(e))
                for k in REQUIRED:
                    if not s.record.get(k):
                        E(where, f"record has no '{k}'")
                for k in s.record:
                    if k not in REQUIRED + OPTIONAL:
                        E(where, f"unknown record field '{k}'")
                layer = voices.get(s.voice, {}).get("layer")
                if layer == "chronicler" and not s.record.get("cites"):
                    E(where, "a Chronicler scene cites its sources ('cites')")
                if s.status and s.status not in STATUSES:
                    E(where, f"status '{s.status}' is not one of {', '.join(STATUSES)}")
                if s.status == "stub" and s.prose.strip():
                    E(where, "a stub has no prose; set status: drafted")
                if s.status in STATUSES[1:] and not s.prose.strip():
                    E(where, f"status '{s.status}' but no prose")
                if s.kind not in KINDS:
                    E(where, f"kind '{s.kind}' is not one of {', '.join(KINDS)}")
                if s.record.get("weight") and s.record["weight"] not in WEIGHTS:
                    E(where, f"weight '{s.record['weight']}' is not one of {', '.join(WEIGHTS)}")
                if s.status == "stub":
                    missing = [k for k in STUB_FIELDS if not s.record.get(k)]
                    if missing:
                        W(where, "a stub needs " + ", ".join(missing) + " before its section's gate G2 (manuscript/PROCEDURE.md)")
                cat, text = s.reveal()
                if cat == "none" and s.kind != "bridge":
                    W(where, "reveals nothing: mark it 'kind: bridge' if it is a transition, or cut it")
                if re.search(r"[.;!?]\s+\S", text.rstrip(".")):
                    W(where, "reveals holds more than one clause (put milestones and plants in 'note')")
                if len(WORD.findall(s.record.get("turn", ""))) > TURN_WORDS:
                    W(where, f"turn is over {TURN_WORDS} words (one shift, about 15-22 words)")
                for p in s.mentioned():
                    if p.startswith("CT-") and p not in registry_ids:
                        E(where, f"mentioned: {p} is not in character_registry.json")
                if s.record.get("reveals") and cat not in REVEAL_CATEGORIES + ["none"]:
                    E(where, f"reveals category '{cat}' is not one of: {', '.join(REVEAL_CATEGORIES)}, or none")
                if s.record.get("reveals") and not text:
                    E(where, "reveals needs a line after the category")
                if ch.meta.get("locked") and s.status != "locked":
                    E(where, "chapter is locked but this scene is not")
                for pat, msg in ((r"^\* \* \*\s*$", "a literal * * * (the build draws breaks; open a scene instead)"),
                                 (r"^#{1,6} ", "a heading inside a chapter (titles and datelines live in front matter)"),
                                 (r"<!-- (layer|pov|year):", "an old layer/pov/year marker (the § line replaces it)")):
                    if re.search(pat, s.prose, re.M):
                        E(where, f"prose contains {msg}")
                for p in s.present():
                    if p.startswith("CT-"):
                        if p not in registry_ids:
                            E(where, f"present: {p} is not in character_registry.json")
                        elif s.start and layer == "pov":
                            f = facts.get(p, {})
                            slack = 1 if f.get("born_approx") else 0
                            endy = s.end[0] if s.end else 9999
                            if f.get("born") and endy < f["born"] - slack:
                                E(where, f"present: {p} is born in {f['born']}, after this scene")
                            if f.get("died") and s.start[0] > f["died"]:
                                E(where, f"present: {p} died in {f['died']}, before this scene")
                            if s.start == s.end and s.start[2]:
                                places.setdefault((p, s.start), []).append((s.record.get("where", ""), where))
                if s.start and layer == "pov":
                    if last_pov and _key(s.start) < _key(last_pov.start) and s.record.get("flashback", "") not in ("yes", "true"):
                        E(where, f"POV time runs back from '{last_pov.id}' ({last_pov.when_raw}); mark the record 'flashback: yes' if meant")
                    last_pov = s
                if s.status == "locked" and not ch.meta.get("locked"):
                    W(where, "scene is locked but its chapter has no 'locked' date")
    for (p, day), xs in places.items():
        wheres = {w for w, _ in xs}
        if len(wheres) > 1:
            W(xs[0][1], f"{p} is in {len(wheres)} places on {fmt_point(day)}: " + " | ".join(sorted(wheres)))
    out += check_threads(sections)
    out += check_walkons(sections)
    out += check_pins(sections, pins, registry_ids)
    out += check_cast(sections, cast if cast is not None else load_cast(MS, out), facts, voices, registry_ids)
    return out


def check_cast(sections, cast, facts, voices, registry_ids):
    """CR-107: the twelve Core POVs, no POV for any of the Five (young Logan Turner 1862–1865 excepted),
    one non-Core POV per interchapter, the recurring caps, and no POV after a death or a set end."""
    if not cast:
        return []
    out = []
    E = lambda w, m: out.append(("error", w, m))
    core = {c["voice"]: c for c in cast.get("core", [])}
    five = set(cast.get("five", {}).get("members", []))
    exceptions = cast.get("five", {}).get("exception", [])
    caps = cast.get("interchapter_caps", {})
    for c in core.values():
        if c.get("person") not in registry_ids:
            E("manuscript/cast.toml", f"core voice '{c['voice']}': {c.get('person')} is not in character_registry.json")
    for p in five | set(caps):
        if p not in registry_ids:
            E("manuscript/cast.toml", f"{p} is not in character_registry.json")

    def five_ok(person, start, end):
        if person not in five:
            return True
        if not start:
            return False
        s0, s1 = _span(start, end)
        for x in exceptions:
            if x.get("person") == person and x.get("_span"):
                p0, p1 = _span(*x["_span"])
                if p0 <= s0 and s1 <= p1:
                    return True
        return False

    def lifespan(person, start, end, where, what):
        if not start or not person:
            return
        f = facts.get(person, {})
        if f.get("died") and start[0] > f["died"]:
            E(where, f"{what}: {person} died in {f['died']}")
        c = next((c for c in core.values() if c.get("person") == person), None)
        if c and c.get("_until") and _key(start) > _key(c["_until"], last=True):
            E(where, f"{what}: {person} holds POV only until {c['until']} (cast.toml)")

    counts = {}
    for sec in sections:
        sp = sec.toml_path
        vs = sec.voices()
        if sec.is_interchapter:
            person = sec.meta.get("person", "")
            pov = [v for v in vs if voices.get(v, {}).get("layer") != "chronicler" and v != "chronicler"]
            if len(pov) != 1 and not sec.meta.get("montage"):
                E(sp, f"an interchapter holds one non-Core POV (has {len(pov)}); only the montage may hold more")
            for v in pov:
                if v in core and not sec.meta.get("montage"):
                    E(sp, f"interchapter voice '{v}' is a Core POV; an interchapter holds a non-Core POV (CR-107 R3)")
            if not five_ok(person, sec.start, sec.end):
                E(sp, f"{person} sits among the Five and holds no POV (CR-107 A4)")
            if person.startswith("CT-"):
                if person not in registry_ids:
                    E(sp, f"person: {person} is not in character_registry.json")
                counts.setdefault(person, []).append(sec)
            lifespan(person if person.startswith("CT-") else "", sec.start, sec.end, sp, "interchapter")
        else:
            for v in vs:
                if v == "chronicler":
                    continue
                if v not in core:
                    E(sp, f"voice '{v}' is not one of the twelve Core POVs (CR-107 R2); a non-Core POV belongs in an interchapter")
                    continue
                if not five_ok(core[v].get("person"), sec.start, sec.end):
                    E(sp, f"voice '{v}' sits among the Five and holds no POV")
                lifespan(core[v].get("person"), sec.start, sec.end, sp, f"voice '{v}'")
        for ch in sec.chapters:
            cp = str(ch.path.relative_to(ROOT)) if ch.path.is_relative_to(ROOT) else str(ch.path)
            for s in ch.scenes:
                if s.voice == "chronicler" or voices.get(s.voice, {}).get("layer") == "chronicler":
                    continue
                where = f"{cp}:{s.line}"
                if sec.is_interchapter:
                    if vs and s.voice not in vs:
                        E(where, f"voice '{s.voice}' is not this interchapter's ({', '.join(vs)})")
                    person = sec.meta.get("person", "")
                elif s.voice not in core:
                    E(where, f"voice '{s.voice}' is not a Core POV; outside an interchapter only the twelve hold POV")
                    continue
                else:
                    person = core[s.voice].get("person", "")
                if not five_ok(person, s.start, s.end):
                    E(where, f"{person} sits among the Five and holds no POV here")
                lifespan(person, s.start, s.end, where, f"voice '{s.voice}'")
    for person, secs in counts.items():
        cap = caps.get(person, 1)
        if len(secs) > cap:
            E(secs[-1].toml_path,
              f"{person} has {len(secs)} interchapters ({', '.join(s.number for s in secs)}); the cap is {cap} (CR-107 R5)")
    return out


def _span(start, end):
    return _key(start), (_key(end, last=True) if end else (9999, 12, 31))


def load_walkon_words():
    if not WALKONS.exists():
        return None
    cfg = tomllib.loads(WALKONS.read_text(encoding="utf-8"))
    return {w.lower() for w in cfg.get("build", [])}, {w.lower() for w in cfg.get("tag_ignore", [])}


def tag_keys(tag, ignore):
    keys = []
    for w in re.findall(r"[a-zà-ÿ]+", tag.lower().replace("’", "'").replace("'s", "")):
        if len(w) > 4 and w.endswith("s") and not w.endswith("ss"):
            w = w[:-1]
        if w not in ignore and w not in keys:
            keys.append(w)
    return keys


def check_walkons(sections):
    """The walk-on register (author, 18 December 2026): a walk-on's one particular, in parentheses after
    its `present` entry, may share no word with another walk-on's tag anywhere in the book, and is never
    only a build word (manuscript/style/walkons.toml). The same walk-on may carry its tag into later scenes."""
    words = load_walkon_words()
    if words is None:
        return []
    build, ignore = words
    out, used = [], {}
    where = lambda s: f"{s.chapter.path.relative_to(ROOT) if s.chapter.path.is_relative_to(ROOT) else s.chapter.path}:{s.line}"
    for s in all_scenes(sections):
        for name, tag in s.walkons():
            keys = tag_keys(tag, ignore)
            builds = [k for k in keys if k in build]
            rest = [k for k in keys if k not in build]
            if builds:
                out.append(("warning", where(s), f"present: {name} ({tag}): a build word ({', '.join(builds)}) is no particular; tools/lint_walkons.py counts it"))
            if not rest:
                out.append(("error", where(s), f"present: {name} ({tag}): the tag gives no particular, only build or common words"))
            who = name.lower()
            for k in rest:
                prev = used.get(k)
                if prev is None:
                    used[k] = (who, name, tag, s.ref)
                elif prev[0] != who:
                    out.append(("error", where(s), f"present: {name} ({tag}): '{k}' is already the particular of {prev[1]} ({prev[2]}) in {prev[3]}"))
    return out


def check_pins(sections, pins, registry_ids):
    """A person present in a scene that falls in a pin's window must be where the pin says.
    Error when the scene lies wholly inside the window; warning when it only overlaps it."""
    out = []
    for pin in pins:
        if pin.person not in registry_ids:
            out.append(("error", f"manuscript/whereabouts.toml pin {pin.n}", f"{pin.person} is not in character_registry.json"))
    for s in all_scenes(sections):
        if not s.start:
            continue
        s0, s1 = _span(s.start, s.end)
        here = f"{s.chapter.path.relative_to(ROOT) if s.chapter.path.is_relative_to(ROOT) else s.chapter.path}:{s.line}"
        for pin in pins:
            if pin.person not in s.present() or not pin.start:
                continue
            p0, p1 = _span(pin.start, pin.end)
            if s0 > p1 or p0 > s1 or not pin.breaks(s.record.get("where", "")):
                continue
            inside = p0 <= s0 and s1 <= p1
            msg = (f"present: {pin.person} is pinned {pin.describe()} for {fmt_when(pin.start, pin.end)}"
                   + ("" if inside else "; the scene overlaps that window, so check the day"))
            out.append(("error" if inside else "warning", here, msg))
    return out


def threads_index(sections):
    """Long-arc threads in reading order: slug -> (planting scene or None, [paying-off scenes])."""
    idx = {}
    for s in all_scenes(sections):
        for t in s.plants():
            idx.setdefault(t, [None, []])
            if idx[t][0] is None:
                idx[t][0] = s
        for t in s.pays_off():
            idx.setdefault(t, [None, []])[1].append(s)
    return idx


def check_threads(sections):
    out, order, planted = [], {}, {}
    sc = all_scenes(sections)
    for i, s in enumerate(sc):
        order[id(s)] = i
    where = lambda s: f"{s.chapter.path.relative_to(ROOT) if s.chapter.path.is_relative_to(ROOT) else s.chapter.path}:{s.line}"
    for s in sc:
        for field_, slugs in (("plants", s.plants()), ("pays-off", s.pays_off())):
            for t in slugs:
                if not THREAD_SLUG.match(t):
                    out.append(("error", where(s), f"{field_}: '{t}' is not a slug (lowercase words joined by hyphens)"))
        for t in s.plants():
            if t in planted:
                out.append(("error", where(s), f"plants: '{t}' is already planted in {planted[t].ref}"))
            else:
                planted[t] = s
        for t in set(s.plants()) & set(s.pays_off()):
            out.append(("error", where(s), f"'{t}' is planted and paid off in the same scene"))
    for s in sc:
        for t in s.pays_off():
            p = planted.get(t)
            if p is None:
                out.append(("error", where(s), f"pays-off: '{t}' is planted nowhere (cut, never written, or misspelt)"))
            elif p is not s and order[id(p)] > order[id(s)]:
                out.append(("error", where(s), f"pays-off: '{t}' is planted later in reading order, in {p.ref}"))
    return out


def load_registry_ids():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return {p["id"] for p in data["people"]}


def load_registry_names():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return {p["id"]: p["display_name"] for p in data["people"]}


def load_cr_ids():
    try:
        data = json.loads(REGISTER.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return set()
    return {r["id"] for r in data.get("requests", []) if r.get("id")}


def load_facts():
    data = tomllib.loads(FACTS.read_text(encoding="utf-8"))
    return {p["id"]: p for p in data.get("person", [])}


# ---------------------------------------------------------------- outputs

def all_scenes(sections):
    return [s for sec in sections for ch in sec.chapters for s in ch.scenes]


def voice_name(voices, v):
    if v in voices:
        return voices[v].get("name", v)
    core = {c["voice"]: c for c in CAST.get("core", [])}
    return core.get(v, {}).get("name", v)


CAST = {}


def cmd_outline(structure, sections, level, voices):
    levels = ["book", "movement", "section", "chapter", "scene"]
    depth = levels.index(level)
    by_slug = {s.slug: s for s in sections}
    print(f"# {structure.get('title', 'Pacifica')}: outline\n")
    for bi, book in enumerate(structure.get("book", []), 1):
        print(f"## Book {ROMAN[bi - 1]}: {book.get('title', '')} ({book.get('span', '')})\n")
        print((book.get("synopsis") or "*Synopsis not yet written.*") + "\n")
        if depth < 1:
            continue
        for mi, mov in enumerate(book.get("movement", []), 1):
            print(f"### Part {bi}.{mi}" + (f": {mov['title']}" if mov.get("title") else "") + "\n")
            if mov.get("synopsis"):
                print(mov["synopsis"] + "\n")
            if depth < 2:
                continue
            for slug in mov.get("sections", []):
                sec = by_slug.get(slug)
                if not sec:
                    continue
                words = sum(s.words for s in all_scenes([sec]))
                state = "planned" if sec.planned else f"{words:,} words"
                pov = ", ".join(voice_name(voices, v) for v in sec.voices())
                print(f"#### {sec.label} (`{slug}`, {state})\n")
                if sec.is_interchapter:
                    print(f"*Interchapter, after {sec.meta.get('outline_after', '')} in the outline* · {sec.meta.get('aspect', '')}\n")
                else:
                    print(f"*{sec.meta.get('span', '')}* · POV: {pov}\n")
                if sec.meta.get("synopsis"):
                    print(sec.meta["synopsis"] + "\n")
                if sec.meta.get("turn"):
                    print(f"**Turn:** {sec.meta['turn']}\n")
                if sec.planned and sec.meta.get("plan"):
                    print(f"**Plan:** {sec.meta['plan']}\n")
                if depth < 3:
                    continue
                for ch in sec.chapters:
                    print(f"- **Chapter {ch.number}** (`{ch.slug}`, {ch.status}) *{ch.meta.get('dateline', '')}*  ")
                    print(f"  {ch.meta.get('synopsis', '')}  ")
                    print(f"  **Turn:** {ch.meta.get('turn', '')}")
                    if depth >= 4:
                        for s in ch.scenes:
                            when = fmt_when(s.start, s.end) if s.start else s.when_raw
                            print(f"  - `{s.id}` · {voice_name(voices, s.voice)} · {when} · {s.words:,} words  ")
                            print(f"    {s.record.get('turn', '')}")
                print()


def spine_gaps(structure, sections):
    """Per book: the longest run of consecutive sections (interchapters aside) with no spine voice."""
    out = []
    for book in structure.get("book", []):
        spine = set(book.get("spine", []))
        secs = [s for s in sections if s.book is book and not s.is_unnumbered]
        if not spine or not secs:
            continue
        best, run = [], []
        for s in secs:
            if spine & set(s.voices()):
                run = []
            else:
                run = run + [s]
                if len(run) > len(best):
                    best = run
        out.append((book, spine, best, len(secs)))
    return out


def cmd_report(structure, sections, findings, voices):
    print("# Manuscript report\n")
    secs = [s for s in sections if not s.is_unnumbered]
    inter = [s for s in sections if s.is_interchapter]
    coda = [s for s in sections if s.is_coda]
    print(f"{len(secs)} sections ({sum(not s.planned for s in secs)} written, {sum(s.planned for s in secs)} planned), "
          f"{len(inter)} interchapters ({sum(not s.planned for s in inter)} written)"
          + (f" and the coda ({'written' if not coda[0].planned else 'planned'})" if coda else "") + ".\n")
    print("| Section | Chapters | Scenes | " + " | ".join(STATUSES) + " | Words |")
    print("|---|---|---|" + "---|" * len(STATUSES) + "---|")
    tot = {k: 0 for k in STATUSES}
    for sec in sections:
        sc = all_scenes([sec])
        counts = {k: sum(s.status == k for s in sc) for k in STATUSES}
        for k in STATUSES:
            tot[k] += counts[k]
        print(f"| {sec.number} `{sec.slug}`{' (planned)' if sec.planned else ''} | {len(sec.chapters)} | {len(sc)} | "
              + " | ".join(str(counts[k]) for k in STATUSES) + f" | {sum(s.words for s in sc):,} |")
    sc = all_scenes(sections)
    print(f"| **All** | {sum(len(s.chapters) for s in sections)} | {len(sc)} | "
          + " | ".join(str(tot[k]) for k in STATUSES) + f" | {sum(s.words for s in sc):,} |\n")
    print("## Share of words by voice\n")
    for sec in (s for s in sections if not s.planned):
        w = {}
        for s in all_scenes([sec]):
            w[s.voice] = w.get(s.voice, 0) + s.words
        total = sum(w.values()) or 1
        parts = ", ".join(f"{voice_name(voices, v)} {100 * n / total:.0f}%" for v, n in sorted(w.items(), key=lambda x: -x[1]))
        print(f"- {sec.number} `{sec.slug}`: {parts}")
    print()
    seen = {}
    for s in sc:
        for p in s.present() + s.mentioned():
            if not p.startswith("CT-") and not p.startswith("the "):
                seen.setdefault(p, set()).add(s.chapter.section.slug)
    if seen:
        recurring = sorted(p for p, secs in seen.items() if len(secs) > 1)
        print("## Names without a registry ID\n")
        print("A name in two or more sections, or named in a CR, should get an ID; a one-section extra stays a name.\n")
        if recurring:
            print("- **In two or more sections:** " + ", ".join(recurring))
        print("- **In one section:** " + ", ".join(sorted(p for p in seen if p not in recurring)) + "\n")
    frame = [s for s in sc if "Thalassia Archive" in s.record.get("where", "")]
    print("## Where the frame shows through\n")
    print("Scenes whose `where` names the Thalassia Archive, that is, where the reading room of c. 2026 is on the page (CR-107 R7).\n")
    for s in frame:
        print(f"- `{s.chapter.section.number}/{s.chapter.slug}/{s.id}`")
    print()
    gaps = spine_gaps(structure, sections)
    if gaps:
        print("## The spine on the page\n")
        print("The longest run of sections in each book whose POVs include none of the book's spine (CR-107 A3), "
              "from the planned voices where a section is not yet written.\n")
        for book, spine, run, n in gaps:
            names = ", ".join(voice_name(voices, v) for v in sorted(spine))
            if run:
                print(f"- {book.get('title', '')} ({names}): {len(run)} of {n} sections, "
                      f"{run[0].number}–{run[-1].number}" if len(run) > 1 else
                      f"- {book.get('title', '')} ({names}): 1 of {n} sections, {run[0].number}")
            else:
                print(f"- {book.get('title', '')} ({names}): every section has a spine POV")
        print()
    missing = [s for s in secs if not s.meta.get("synopsis")]
    if missing:
        print(f"## Synopses not yet written\n\n{len(missing)} sections: " + ", ".join(s.number for s in missing) + "\n")
    idx = threads_index(sections)
    planted = [t for t, (p, _) in idx.items() if p]
    open_ = [t for t in planted if not idx[t][1]]
    print("## Threads\n")
    print(f"{len(planted)} threads planted, {len(open_)} open; `outline.py threads` lists them.\n")
    errs = [f for f in findings if f[0] == "error"]
    warns = [f for f in findings if f[0] == "warning"]
    print(f"## Findings: {len(errs)} errors, {len(warns)} warnings\n")
    for lvl, where, msg in errs + warns:
        print(f"- **{lvl}** `{where}`: {msg}")


def thread_cell(s, idx):
    """What cutting this scene would break: its plants with their payoffs, its payoffs with their plant."""
    parts = []
    for t in s.plants():
        pays = idx.get(t, [None, []])[1]
        parts.append(f"plants `{t}`: " + (", ".join(f"`{p.ref}`" for p in pays) if pays else "open"))
    for t in s.pays_off():
        p = idx.get(t, [None, []])[0]
        parts.append(f"pays off `{t}` from " + (f"`{p.ref}`" if p else "nowhere"))
    return "; ".join(parts)


def cmd_prune(sections, voices, idx=None):
    idx = idx if idx is not None else threads_index(sections)
    print("# Prune sheet\n")
    print("Each section's scenes grouped by what they reveal, with their turns. A scene that shows nothing "
          "another has not, and turns nothing, is a candidate to cut; the decision is the author's. The threads "
          "column shows what a cut would break: the scenes that pay off what this one plants, and the plant of "
          "what it pays off.\n")
    for sec in (s for s in sections if not s.planned):
        print(f"## {sec.label} (`{sec.slug}`)\n")
        print("| Reveals | Scene | Voice | Words | What it reveals | Turn | Threads |")
        print("|---|---|---|---|---|---|---|")
        order = ["none"] + REVEAL_CATEGORIES
        scenes = all_scenes([sec])
        bridges = [s for s in scenes if s.kind == "bridge"]
        rows = sorted((s for s in scenes if s.kind != "bridge"),
                      key=lambda s: (order.index(s.reveal()[0]) if s.reveal()[0] in order else 99))
        for s in rows:
            cat, text = s.reveal()
            flag = "**none**" if cat == "none" else cat
            print(f"| {flag} | `{s.chapter.slug}/{s.id}` | {voice_name(voices, s.voice)} | {s.words:,} | {text} | {s.record.get('turn', '')} | {thread_cell(s, idx)} |")
        print()
        if bridges:
            print("Bridges (transitions, not cut candidates): " + ", ".join(
                f"`{s.chapter.slug}/{s.id}` ({s.words} words)" + (f", {thread_cell(s, idx)}" if thread_cell(s, idx) else "")
                for s in bridges) + "\n")


def cmd_walkons(sections):
    """The walk-on register in reading order, and the walk-ons of unlocked chapters still without a tag."""
    print("# Walk-on register\n")
    print("Each walk-on's one particular, from `present` (`name (particular)`). `outline.py check` refuses a "
          "particular that shares a word with another walk-on's.\n")
    n = 0
    for s in all_scenes(sections):
        for name, tag in s.walkons():
            print(f"- `{s.ref}` {name}: *{tag}*")
            n += 1
    if not n:
        print("None yet.")
    print("\n## Without a tag (unlocked chapters)\n")
    m = 0
    for s in all_scenes(sections):
        if s.chapter.meta.get("locked"):
            continue
        for p in s.present():
            if not p.startswith("CT-") and not WALKON_TAG.match(p):
                print(f"- `{s.ref}` {p}")
                m += 1
    if not m:
        print("None.")


def cmd_threads(sections, idx):
    """The ledger: threads planted in these sections, open first, then paid off."""
    secs = {sec.slug for sec in sections}
    rows = [(t, p, pays) for t, (p, pays) in idx.items() if p and p.chapter.section.slug in secs]
    open_ = [r for r in rows if not r[2]]
    paid = [r for r in rows if r[2]]
    print("# Threads\n")
    print(f"{len(rows)} threads planted, {len(open_)} open, {len(paid)} paid off.\n")
    print("## Open\n")
    print("Planted and not yet paid off in any scene, stubs included. Each is owed somewhere ahead.\n")
    for t, p, _ in open_:
        note = p.record.get("note", "")
        print(f"- `{t}`: planted in `{p.ref}`" + (f". {note}" if note else ""))
    print("\n## Paid off\n")
    for t, p, pays in paid:
        print(f"- `{t}`: `{p.ref}` → " + ", ".join(f"`{x.ref}`" for x in pays))
    print()


def cmd_timeline(sections, voices):
    print("# Timeline (story time)\n")
    print("| When | Voice | Scene | Where |")
    print("|---|---|---|---|")
    sc = [s for s in all_scenes(sections) if s.start]
    for s in sorted(sc, key=lambda s: _key(s.start)):
        print(f"| {fmt_when(s.start, s.end)} | {voice_name(voices, s.voice)} | "
              f"`{s.chapter.section.number}/{s.chapter.slug}/{s.id}` | {s.record.get('where', '')} |")


def cmd_characters(sections, ids, pins=()):
    names, facts = load_registry_names(), load_facts()
    sc = [s for s in all_scenes(sections) if s.start]
    people = ids or sorted({p for s in sc for p in s.present() + s.mentioned() if p.startswith("CT-")}
                           | {pin.person for pin in pins})
    print("# Character tracks\n")
    print("Scenes and pins (manuscript/whereabouts.toml) in story order.\n")
    for p in people:
        f = facts.get(p, {})
        print(f"## {p}: {names.get(p, '(not in registry)')}\n")
        rows = []
        for s in (s for s in sc if p in s.present() + s.mentioned()):
            if p not in s.present():
                rows.append((_key(s.start), f"- {fmt_when(s.start, s.end)}: mentioned in `{s.chapter.slug}/{s.id}`"))
                continue
            age = ""
            if f.get("born"):
                a = s.start[0] - f["born"]
                age = f", age {'about ' if f.get('born_approx') else ''}{a}" if a >= 0 else ""
            rows.append((_key(s.start), f"- {fmt_when(s.start, s.end)}{age}: `{s.chapter.slug}/{s.id}`, {s.record.get('where', '')}"))
        for pin in pins:
            if pin.person == p and pin.start:
                rows.append((_key(pin.start), f"- {fmt_when(pin.start, pin.end)}: **pinned** {pin.describe()}"
                             + (f". {pin.note}" if pin.note else "")))
        for _, line in sorted(rows, key=lambda r: r[0]):
            print(line)
        print()


def cmd_affected(sections, crs):
    """Chapters whose front-matter canon names a CR or, for a base CR, any of its amendments (CR-108 → CR-108-R2)."""
    print("# Chapters that rest on " + ", ".join(crs) + "\n")
    hits = []
    for sec in sections:
        for ch in sec.chapters:
            got = [c for c in ch.meta.get("canon", [])
                   if any(c == cr or (re.fullmatch(r"CR-\d+", cr) and c.startswith(cr + "-R")) for cr in crs)]
            if got:
                hits.append((sec, ch, got))
    if not hits:
        print("None.")
        return
    print("| Chapter | Status | Locked | Through |")
    print("|---|---|---|---|")
    for sec, ch, got in hits:
        print(f"| {sec.number} `{sec.slug}/{ch.slug}` | {ch.status} | {ch.meta.get('locked', '')} | {', '.join(got)} |")
    locked = [h for h in hits if h[1].meta.get("locked")]
    if locked:
        print(f"\n{len(locked)} locked: a change to these CRs reopens them only on the author's word (manuscript/AGENTS.md).")


def cmd_render(structure, sections, edition, voices):
    by_slug = {s.slug: s for s in sections}
    print(f"# {structure.get('title', 'Pacifica')}\n")
    for bi, book in enumerate(structure.get("book", []), 1):
        secs = [by_slug[x] for m in book.get("movement", []) for x in m.get("sections", []) if x in by_slug and not by_slug[x].planned]
        if not secs:
            continue
        print(f"# Book {ROMAN[bi - 1]}: {book.get('title', '')}\n")
        for mi, mov in enumerate(book.get("movement", []), 1):
            msecs = [by_slug[x] for x in mov.get("sections", []) if x in by_slug and not by_slug[x].planned]
            if not msecs:
                continue
            print(f"## Part {mi}" + (f": {mov['title']}" if mov.get("title") else "") + "\n")
            for sec in msecs:
                if edition == "review":
                    print(f"<!-- {sec.kind} {sec.number} {sec.slug}: {sec.meta.get('title', '')} -->\n")
                for ch in sec.chapters:
                    if sec.is_coda:
                        print(f"### {sec.meta.get('title', 'Coda')}\n")
                    elif sec.is_interchapter:
                        print(f"### {ch.meta.get('dateline', '') or sec.meta.get('heading', '')}\n")
                    else:
                        print(f"### Chapter {ch.number}\n")
                        print(f"*{ch.meta.get('dateline', '')}*\n")
                    if ch.preamble:
                        print(ch.preamble + "\n")
                    for k, s in enumerate(ch.scenes):
                        if k:
                            print("* * *\n")
                        if edition == "review":
                            when = fmt_when(s.start, s.end) if s.start else s.when_raw
                            layer = voices.get(s.voice, {}).get("layer", "")
                            label = voice_name(voices, s.voice) + (", POV" if layer == "pov" else "")
                            print(f"**[{s.id} · {label} · {when}]**\n")
                        prose = s.prose if edition == "review" else re.sub(r"\n?<!--.*?-->\n?", "\n", s.prose, flags=re.S).strip("\n")
                        if prose:
                            print(prose + "\n")
                        elif edition == "review":
                            print(f"*(stub)* {s.record.get('synopsis', '')}\n")


def cmd_layout(structure, sections, apply: bool, ms: Path = MS):
    """Rename folders and chapter files to the layout rule, with git mv. Prints the moves."""
    moves = []
    for sec, folder, files in layout_plan(structure, sections):
        if sec.dir is None or not sec.dir.exists():
            continue
        target = ms / folder
        for ch in sec.chapters:
            if ch.path.name != files[ch.slug]:
                moves.append((ch.path, ch.path.with_name(files[ch.slug])))
        if sec.dir != target:
            moves.append((sec.dir, target))
    for src, dst in moves:
        print(f"{src.relative_to(ms)}  ->  {dst.relative_to(ms)}")
    if not moves:
        print("layout: every folder and file already in order")
        return 0
    if not apply:
        print(f"layout: {len(moves)} moves; run with --apply to make them (git mv)")
        return 0
    for src, dst in moves:
        dst.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(["git", "mv", str(src), str(dst)], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            src.rename(dst)
    for d in sorted((p for p in ms.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts)):
        if not any(d.iterdir()):
            d.rmdir()
    print(f"layout: {len(moves)} moves made")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    o = sub.add_parser("outline")
    o.add_argument("--level", default="chapter", choices=["book", "movement", "section", "chapter", "scene"])
    for name in ("outline", "report", "prune", "timeline", "render", "threads", "walkons"):
        p = o if name == "outline" else sub.add_parser(name)
        p.add_argument("--section", help="only this section (its slug or its number, e.g. 1.1.2)")
        if name == "render":
            p.add_argument("--edition", default="reader", choices=["reader", "review"])
    c = sub.add_parser("characters")
    c.add_argument("ids", nargs="*")
    lay = sub.add_parser("layout", help="rename folders and chapter files to reading order")
    lay.add_argument("--apply", action="store_true")
    a = sub.add_parser("affected")
    a.add_argument("crs", nargs="+", metavar="CR-ID")
    args = ap.parse_args(argv)

    structure, sections, findings = load_book()
    voices = load_voices(MS)
    pins = load_pins(MS, findings)
    CAST.update(load_cast(MS, findings))
    findings = check(structure, sections, findings, voices=voices, pins=pins, cast=CAST)
    idx = threads_index(sections)  # over the whole book, before any --section filter
    if getattr(args, "section", None):
        sections = [s for s in sections if args.section in (s.slug, s.number)]
        if not sections:
            ap.error(f"no section '{args.section}' in structure.toml")
    if args.cmd == "check":
        errs = [f for f in findings if f[0] == "error"]
        for lvl, where, msg in findings:
            print(f"{lvl.upper():7} {where}: {msg}")
        n = len(all_scenes(sections))
        ni = sum(s.is_interchapter for s in sections)
        nc = sum(s.is_coda for s in sections)
        print(f"{'FAIL' if errs else 'OK'}: {len(sections) - ni - nc} sections, {ni} interchapters"
              + (", the coda" if nc else "") + f", {n} scenes, "
              f"{len(errs)} errors, {len(findings) - len(errs)} warnings")
        return 1 if errs else 0
    if args.cmd == "layout":
        return cmd_layout(structure, sections, args.apply)
    if args.cmd == "outline":
        cmd_outline(structure, sections, args.level, voices)
    elif args.cmd == "report":
        cmd_report(structure, sections, findings, voices)
    elif args.cmd == "prune":
        cmd_prune(sections, voices, idx)
    elif args.cmd == "timeline":
        cmd_timeline(sections, voices)
    elif args.cmd == "characters":
        cmd_characters(sections, args.ids, pins)
    elif args.cmd == "affected":
        cmd_affected(sections, args.crs)
    elif args.cmd == "threads":
        cmd_threads(sections, idx)
    elif args.cmd == "walkons":
        cmd_walkons(sections)
    elif args.cmd == "render":
        cmd_render(structure, sections, args.edition, voices)
    return 0


if __name__ == "__main__":
    sys.exit(main())
