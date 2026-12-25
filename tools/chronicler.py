#!/usr/bin/env python3
"""The Chronicler's workbench: the finding aid, the cards, the drafting packet and the audit.

    python3 tools/chronicler.py catalog [--uses]            check the finding aid; map every
                                                            Chronicler scene's `cites` to its papers
    python3 tools/chronicler.py cards 1.1.3                 check a section's cards; print its thread
    python3 tools/chronicler.py packet 1.1.3 the-gazette    write the drafting packet (--out DIR)
    python3 tools/chronicler.py blind 1.1.3 the-gazette     write two blind readers' packets (--out DIR)
    python3 tools/chronicler.py audit 1.1.3 [the-landlord]  print the review material
    python3 tools/chronicler.py sheet 1.1.3 [the-gazette]   the record sheet for G2 (the author's read)
    python3 tools/chronicler.py thread 1.1                  a movement's Chronicler passages alone, in order

The method is in manuscript/style/chronicler_craft.md; PROCEDURE.md ("Chronicler passages") says
when each command runs. Only `catalog` and `cards` can fail (exit 1), and only on the record: a
paper without an id, a card naming a paper the finding aid does not hold. Nothing here judges
prose; `audit` lays out what a reviewer reads and decides nothing.
"""

import argparse
import random
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outline  # noqa: E402

ROOT = outline.ROOT
MS = outline.MS
CRAFT = Path("style") / "chronicler_craft.md"
AID = Path("archive") / "finding_aid.toml"
PAIRS = Path("style") / "chronicler_pairs.md"
# The known passages a new one is read among: three that readers held on to, one replaced
# version from the middle, two from the bottom. Never two versions of one passage (outputs/sessions/20261225-blind-reader-test/).
BLIND_ANCHORS = ["three-fires:now", "london-and-washington:now", "the-opening-managed:now",
                 "who-rode-ahead:before", "the-bridge:before", "different-doors:before"]

KINDS = ["letter", "diary", "memoir", "interview", "workaday", "register", "law", "court",
         "report", "petition", "treaty", "periodical", "life", "school-text", "artifact"]
STANDINGS = ["real", "analogue", "in-world"]
JOBS = ["essay", "forensic", "compression", "epigraph", "frame"]
LENSES = ["opposing-forces", "internal-contradictions", "competing-priorities",
          "determining-factors", "hidden-meanings", "before-and-after"]
SPECULATION = ["none", "marked"]
# What a card must carry, by job (chronicler_craft.md, section 2).
CARD_NEEDS = {
    "essay": ["question", "foil", "docs", "collision", "limit", "stops_on"],
    "forensic": ["question", "foil", "docs", "collision", "limit", "stops_on"],
    "compression": ["question", "docs", "already_dramatized", "stops_on"],
    "epigraph": ["docs"],
    "frame": ["question", "docs", "stops_on"],
}
WORDS_PER_PAPER = 110  # papers in play: about one per 110 words of target
# CR-107 R7: where the c. 2026 room shows through (plus the coda).
FRAME_SECTIONS = {"1.1.1", "2.2.4", "3.1.4", "3.3.8", "Coda"}
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

GUESS = re.compile(r"\b(may have|might have|must have|would have|could have|cannot have|can't have|"
                   r"perhaps|probably|likely|surely|no doubt|I suspect|it seems|seems to|seem to|"
                   r"appears to|presumably|doubtless)\b", re.I)
SHOUT = re.compile(r"(\bin fact\b|\brather\b(?! than)|\breveal(?:s|ed|ing)?\b|\ba closer look\b|^yet\b|"
                   r"\bindeed\b|\bunderscore[sd]?\b|\bdemonstrate[sd]?\b|\billustrate[sd]?\b)", re.I)
FIRST = re.compile(r"\b(I|me|my|mine|myself)\b")
PLURAL = re.compile(r"\b(we|us|our|ours)\b", re.I)
WASWERE = re.compile(r"\b(was|were)\b", re.I)
YEAR = re.compile(r"\b(1[5-9]\d\d|20\d\d)\b")
MONEY = re.compile(r"(\$|£|\b\d[\d,.]*\b|\b(dollars?|pounds?|pesos?|reales|shillings?|percent|"
                   r"hundred|thousand|million)\b)", re.I)
QUOTE = re.compile(r"[\"“]([^\"”]{8,}?)[\"”]")
ARCHIVE = re.compile(r"\b(this archive|Thalassia Archive|reading room)\b", re.I)
ING = re.compile(r"^[\"“‘(]?([A-Z][a-z]+ing)\b")
NOT_PARTICIPLES = {"During", "Nothing", "Something", "Everything", "Anything", "King", "Spring", "Morning",
                   "Evening", "Sterling", "Wyoming", "Bring", "Thing", "Wing", "Ring", "Sing", "Ceiling"}
ABBR = re.compile(r"\b(Mr|Mrs|Dr|St|Ft|Gen|Col|Capt|Lt|No|vol|ed|eds|pp|p|[A-Z])\.")


# ---------------------------------------------------------------- text helpers

def norm(s: str) -> str:
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace("*", "")
    s = re.sub(r"^(the|a|an)\s+", "", s.strip())
    return re.sub(r"\s+", " ", s)


def sentences(text: str) -> list:
    text = re.sub(r"\s+", " ", text.replace("*", "")).strip()
    if not text:
        return []
    text = ABBR.sub(lambda m: m.group(1) + "\u2024", text)
    parts = re.split(r"(?<=[.!?])[\"”’)]?\s+(?=[\"“‘(]?[A-Z0-9])", text)
    return [p.replace("\u2024", ".").strip() for p in parts if p.strip()]


def paragraphs(prose: str) -> list:
    return [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip()]


def words(text: str) -> int:
    return outline.count_words(text)


# ---------------------------------------------------------------- the finding aid

def load_aid(ms: Path, findings: list) -> dict:
    """Returns {'docs': {id: doc}, 'silences': {id: silence}}; problems go to findings."""
    path = ms / AID
    out = {"docs": {}, "silences": {}}
    if not path.exists():
        findings.append(("error", str(path), "no finding aid"))
        return out
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        findings.append(("error", str(path), str(e)))
        return out
    for d in data.get("doc", []):
        did = d.get("id", "")
        where = f"{path.name}: {did or d.get('title', '?')}"
        if not SLUG.match(did):
            findings.append(("error", where, "id missing or not a slug"))
            continue
        if did in out["docs"]:
            findings.append(("error", where, "id given twice"))
        for k in ("title", "kind", "standing"):
            if not d.get(k):
                findings.append(("error", where, f"no '{k}'"))
        if d.get("kind") and d["kind"] not in KINDS:
            findings.append(("error", where, f"kind '{d['kind']}' is not one of {', '.join(KINDS)}"))
        if d.get("standing") and d["standing"] not in STANDINGS:
            findings.append(("error", where, f"standing '{d['standing']}' is not one of {', '.join(STANDINGS)}"))
        if d.get("standing") == "analogue" and not d.get("differs"):
            findings.append(("warning", where, "an analogue says how Pacifica's text differs ('differs')"))
        for q in d.get("quote", []):
            if not q.get("text") or not q.get("first"):
                findings.append(("error", where, "a quote needs 'text' and 'first'"))
        out["docs"][did] = d
    for s in data.get("silence", []):
        sid = s.get("id", "")
        where = f"{path.name}: silence {sid or '?'}"
        if not SLUG.match(sid):
            findings.append(("error", where, "id missing or not a slug"))
            continue
        for k in ("question", "canon"):
            if not s.get(k):
                findings.append(("error", where, f"no '{k}'"))
        for w in s.get("witnesses", []):
            if w not in out["docs"]:
                findings.append(("error", where, f"witness '{w}' is not in the finding aid"))
        out["silences"][sid] = s
    return out


def names(doc: dict) -> list:
    """A paper's title and aliases (a silence's aliases: a `cites` clause may name a silence)."""
    return [n for n in [doc.get("title", "")] + list(doc.get("aliases", [])) if n]


def match_clause(clause: str, docs: dict) -> list:
    """The papers a `cites` clause names: a title or alias inside the clause, or the clause inside one."""
    c = norm(clause)
    hits = []
    for did, d in docs.items():
        for n in names(d):
            n2 = norm(n)
            if len(n2) >= 6 and (n2 in c or (len(c) >= 12 and c in n2)):
                hits.append(did)
                break
    return hits


def named_in(prose: str, docs: dict) -> list:
    """Papers whose title or an alias of nine letters or more appears in the prose."""
    p = norm(prose)
    hits = []
    for did, d in docs.items():
        if any(len(norm(n)) >= 9 and norm(n) in p for n in names(d)):
            hits.append(did)
    return hits


def catalogued_quote(text: str, docs: dict):
    t = norm(text).strip(' ."\'')
    for did, d in docs.items():
        for q in d.get("quote", []):
            qt = norm(q.get("text", "")).strip(' ."\'')
            if qt and (qt in t or t in qt):
                return did
    return None


# ---------------------------------------------------------------- the book

class Book:
    def __init__(self, ms: Path = MS):
        self.ms = ms
        self.structure, self.sections, self.findings = outline.load_book(ms)
        self.voices = outline.load_voices(ms)
        self.aid = load_aid(ms, self.findings)
        self.order = [s for sec in self.sections for ch in sec.chapters for s in ch.scenes]
        for s in self.order:
            try:
                s.start, s.end = outline.parse_when(s.when_raw)
            except ValueError:
                pass

    def is_chronicler(self, scene) -> bool:
        return self.voices.get(scene.voice, {}).get("layer") == "chronicler"

    def section(self, key: str):
        for sec in self.sections:
            if key in (sec.number, sec.slug):
                return sec
        hits = [sec for sec in self.sections if sec.slug.startswith(key)]
        return hits[0] if len(hits) == 1 else None

    def chronicler_scenes(self, sec=None):
        pool = self.order if sec is None else [s for ch in sec.chapters for s in ch.scenes]
        return [s for s in pool if self.is_chronicler(s)]

    def scene(self, slug: str):
        hits = [s for s in self.order if s.id == slug]
        return hits[0] if hits else None

    def sidecar(self, sec, findings: list) -> dict:
        """The section's chronicler.toml: its cards, and section keys such as archive_slot."""
        if sec.dir is None:
            return {}
        path = sec.dir / "chronicler.toml"
        if not path.exists():
            return {}
        try:
            return tomllib.loads(path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as e:
            findings.append(("error", str(path), str(e)))
            return {}

    def cards(self, sec, findings: list) -> dict:
        return self.sidecar(sec, findings).get("card", {})


def cites(scene) -> list:
    return [c.strip() for c in scene.record.get("cites", "").split(";") if c.strip()]


def target(scene) -> int:
    try:
        return int(scene.record.get("target", "0"))
    except ValueError:
        return 0


def report(findings: list) -> int:
    errs = [f for f in findings if f[0] == "error"]
    for lvl, where, msg in findings:
        print(f"{lvl.upper()}: {where}: {msg}")
    return 1 if errs else 0


# Surnames more than one person in the book carries, with the names that may stand beside them
# (author, 25 December 2026; style/chronicler_craft.md, section 5).
FAMILIES = {
    "Thorne": "El[ií]as|Reuben|Hannah|Julian",
    "Vance": "Caleb|Marcus|Daniel|Jack",
    "Pruett": "Silas|Henry",
    "Merritt": "Silas|Abigail",
    "Kuroda": "Kiyo[a-z]+|Seiki",  # the family name comes first
    "Uehara": "Hisa",
}
SHARED = re.compile(r"\b(" + "|".join(FAMILIES) + r")\b")
TITLED = re.compile(r"(?:\bMr\.|\bMrs\.|\bMiss)\s+$")
ROW = re.compile(r"[A-Z][\w’'éíóáʻ-]+,? and $|[A-Z][\w’'éíóáʻ-]+, $")
HOUSE = re.compile(r"\b[Tt]he $")


def bare_surnames(prose: str) -> list:
    """A shared surname standing alone in his own voice: quotations, italics, rows of surnames and the family's land excepted."""
    own = "\n".join(ln for ln in prose.split("\n") if not ln.startswith(">"))
    own = re.sub(r'"[^"]*"|“[^”]*”|\*[^*]+\*', lambda m: "·" * len(m.group(0)), own)
    out = []
    for m in SHARED.finditer(own):
        before = own[max(0, m.start() - 60):m.start()]
        first = FAMILIES[m.group(1)]
        if re.search(rf"\b(?:{first})\s+$", before) or re.match(rf"\s+(?:{first})\b", own[m.end():]):
            continue
        if TITLED.search(before) or ROW.search(before):
            continue
        if HOUSE.search(before) and re.match(r" [a-z]", own[m.end():]):
            continue
        out.append(own[max(0, m.start() - 40):m.end() + 25].replace("\n", " ").strip())
    return out


# ---------------------------------------------------------------- catalog

def cmd_catalog(book: Book, uses: bool) -> int:
    docs, sil = book.aid["docs"], book.aid["silences"]
    counts = {k: sum(1 for d in docs.values() if d.get("standing") == k) for k in STANDINGS}
    print(f"Finding aid: {len(docs)} papers ({', '.join(f'{k} {v}' for k, v in counts.items())}), "
          f"{len(sil)} silences.")
    cited_by, unmatched, total = {}, [], 0
    for s in book.chronicler_scenes():
        for c in cites(s):
            total += 1
            hits = match_clause(c, docs)
            quiet = [] if hits else match_clause(c, sil)
            for h in hits:
                cited_by.setdefault(h, []).append(s.id)
            if not hits and not quiet:
                unmatched.append((s, c))
            if uses:
                shown = ", ".join(hits) or (f"silence {quiet[0]}" if quiet else "(not in the finding aid)")
                print(f"  {s.ref}: {c}  ->  {shown}")
    print(f"`cites` clauses of {len(book.chronicler_scenes())} Chronicler scenes: {total - len(unmatched)} "
          f"of {total} name a paper or a silence in the finding aid.")
    if unmatched:
        print("Not in the finding aid (add the paper, or an alias, or reword the clause):")
        for s, c in unmatched:
            print(f"  {s.ref}: {c}")
    multi = {d: sorted(set(v)) for d, v in cited_by.items() if len(set(v)) > 1}
    if multi:
        print("Papers cited by more than one scene (they must keep one character):")
        for d, v in sorted(multi.items()):
            print(f"  {d}: {', '.join(v)}")
    idle = sorted(set(docs) - set(cited_by))
    if idle:
        print(f"Papers no `cites` line names ({len(idle)}): {', '.join(idle)}")
    stray = [(lvl, w, m) for lvl, w, m in book.findings if AID.name in w]
    stray += [("warning", s.ref, f"a bare surname in his own voice, use the first name: {b}")
              for s in book.chronicler_scenes() for b in bare_surnames(s.prose)]
    return report(stray)


# ---------------------------------------------------------------- cards

def check_cards(book: Book, sec, findings: list) -> dict:
    cards = book.cards(sec, findings)
    docs, sil = book.aid["docs"], book.aid["silences"]
    path = f"{sec.number} chronicler.toml"
    scenes = {s.id: s for s in book.chronicler_scenes(sec)}
    for slug in cards:
        if slug not in scenes:
            findings.append(("error", path, f"card '{slug}' has no Chronicler scene in this section"))
    for slug, s in scenes.items():
        where = f"{path} [{slug}]"
        card = cards.get(slug)
        if card is None:
            findings.append(("warning", where, "no card (PROCEDURE.md, Stage 2)"))
            continue
        job = card.get("job", "")
        if job not in JOBS:
            findings.append(("error", where, f"job '{job}' is not one of {', '.join(JOBS)}"))
            continue
        for k in CARD_NEEDS[job]:
            if not card.get(k):
                findings.append(("warning", where, f"a {job} card needs '{k}'"))
        if card.get("lens") and card["lens"] not in LENSES:
            findings.append(("warning", where, f"lens '{card['lens']}' is not one of {', '.join(LENSES)}"))
        if card.get("speculation", "none") not in SPECULATION:
            findings.append(("error", where, f"speculation is 'none' or 'marked'"))
        for field in ("docs", "background"):
            for d in card.get(field, []):
                if d not in docs:
                    findings.append(("error", where, f"{field}: '{d}' is not in the finding aid"))
        for d in card.get("docs", []):
            if d in docs and not docs[d].get("agenda"):
                findings.append(("warning", where, f"'{d}' is in play but its agenda is not researched (Stage 3)"))
        for x in card.get("silences", []):
            if x not in sil:
                findings.append(("error", where, f"silence '{x}' is not in the finding aid"))
        n, t = len(card.get("docs", [])), target(s)
        waived = set(card.get("waive", []))
        if waived and not card.get("waive_note"):
            findings.append(("warning", where, "a waiver says why and on whose word ('waive_note')"))
        if t and "budget" not in waived:
            room = max(1, round(t / WORDS_PER_PAPER))
            if n > room:
                findings.append(("warning", where, f"{n} papers in play for a {t}-word target "
                                 f"(about one per {WORDS_PER_PAPER} words: {room}); move some to background or raise the target"))
        if job == "forensic" and n < 2:
            findings.append(("warning", where, "a forensic card weighs at least two witnesses"))
        if card.get("frame") and sec.number not in FRAME_SECTIONS:
            findings.append(("warning", where, f"the 2026 frame shows only at {', '.join(sorted(FRAME_SECTIONS))} (CR-107 R7)"))
        for x in card.get("pairs", []):
            if x not in load_pairs(book.ms):
                findings.append(("warning", where, f"pair '{x}' is not in {PAIRS}"))
        for ex in card.get("exemplars", []):
            e = book.scene(ex)
            if e is None or not book.is_chronicler(e):
                findings.append(("warning", where, f"exemplar '{ex}' is not a Chronicler scene"))
            elif e.status != "locked":
                findings.append(("warning", where, f"exemplar '{ex}' is not locked"))
    return cards


def cmd_cards(book: Book, key: str) -> int:
    sec = book.section(key)
    if sec is None:
        print(f"no section '{key}'")
        return 1
    findings = []
    cards = check_cards(book, sec, findings)
    docs = book.aid["docs"]
    print(f"## {sec.label}: the Chronicler's thread\n")
    print("| scene | status | words / target | job | lens | question | papers in play |")
    print("|---|---|---|---|---|---|---|")
    for s in book.chronicler_scenes(sec):
        c = cards.get(s.id, {})
        papers = ", ".join(f"{d} ({docs[d]['kind']})" if d in docs else d for d in c.get("docs", []))
        print(f"| {s.id} | {s.status} | {s.words} / {target(s) or '-'} | {c.get('job', '-')} | "
              f"{c.get('lens', '-')} | {c.get('question', '-')} | {papers or '-'} |")
    print()
    return report(findings)


# ---------------------------------------------------------------- packet

def doc_block(did: str, d: dict) -> str:
    keys = ["kind", "standing", "date", "creator", "audience", "agenda", "says", "omits",
            "credibility", "held", "differs", "canon"]
    lines = [f"### {d.get('title', did)} (`{did}`)"]
    for k in keys:
        v = d.get(k)
        if v:
            lines.append(f"- **{k}:** {', '.join(v) if isinstance(v, list) else v}")
    for q in d.get("quote", []):
        lines.append(f"- **printed wording:** \"{q['text']}\" (first in {q['first']})")
    return "\n".join(lines)


def text_before(book: Book, scene, limit: int) -> str:
    """The last `limit` words the reader has read, in reading order. Undrafted scenes in between
    are named with their synopsis: the packet says so rather than skipping them silently."""
    idx = book.order.index(scene)
    chunks, n = [], 0
    for s in reversed(book.order[:idx]):
        if not s.prose.strip():
            chunks.insert(0, f"[{s.ref} · {s.voice}, NOT DRAFTED YET: the passage must follow it]\n\n"
                             f"synopsis: {s.record.get('synopsis', '')}\nbuild: {s.record.get('build', '')}")
            continue
        body = s.prose.strip()
        w = words(body)
        if n + w > limit:
            paras = paragraphs(body)
            keep = []
            for p in reversed(paras):
                keep.insert(0, p)
                if n + words("\n\n".join(keep)) >= limit:
                    break
            chunks.insert(0, f"[… {s.ref} · {s.voice}]\n\n" + "\n\n".join(keep))
            break
        chunks.insert(0, f"[{s.ref} · {s.voice}]\n\n{body}")
        n += w
    return "\n\n".join(chunks)


def text_after(book: Book, scene, limit: int = 150) -> str:
    idx = book.order.index(scene)
    for s in book.order[idx + 1:]:
        if s.prose.strip():
            ws = s.prose.strip().split()
            return f"[{s.ref} · {s.voice}]\n\n" + " ".join(ws[:limit]) + (" …" if len(ws) > limit else "")
        return (f"[{s.ref} · {s.voice}, not drafted]\n\nsynopsis: {s.record.get('synopsis', '')}\n"
                f"build: {s.record.get('build', '')}")
    return "(the end of the book so far)"


def craft_sections(ms: Path) -> str:
    path = ms / CRAFT
    if not path.exists():
        return "(manuscript/style/chronicler_craft.md is missing)"
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## 3\..*?(?=^## 6\.|\Z)", text, re.S | re.M)
    body = m.group(0).strip() if m else text
    return re.sub(r"^## ", "### ", body, flags=re.M)


def load_pairs(ms: Path) -> dict:
    """The approved before-and-after pairs: slug -> {lead, before}. The after is the scene itself."""
    path = ms / PAIRS
    if not path.exists():
        return {}
    out = {}
    for block in re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        slug, body = block.split("\n", 1)
        lead, _, old = body.partition("### Before")
        if old.strip():
            out[slug.strip()] = {"lead": lead.strip(), "before": old.strip()}
    return out


def choose_pairs(book: Book, card: dict, scene) -> list:
    """The card's own `pairs`, or the two whose length is nearest the scene's target."""
    pairs = load_pairs(book.ms)
    named = [x for x in card.get("pairs", []) if x in pairs]
    if named:
        return [(x, pairs[x]) for x in named]
    t = target(scene) or 350
    usable = [x for x in pairs if x != scene.id and book.scene(x) is not None]
    usable.sort(key=lambda x: abs(words(book.scene(x).prose) - t))
    return [(x, pairs[x]) for x in usable[:2]]


def build_packet(book: Book, sec, scene, before: int = 600) -> str:
    findings = []
    cards = check_cards(book, sec, findings)
    card = cards.get(scene.id, {})
    docs, sil = book.aid["docs"], book.aid["silences"]
    out = [f"# Drafting packet: {sec.number} {scene.id}",
           "",
           "Draft this Chronicler passage as the continuation of \"The text before\" (section 6). "
           "Its research is on the card and in the papers below; its method is in section 8. "
           "Use only what these papers, `research.md` and canon give. Mark every guess. "
           "Hang each paragraph's first sentence on the one before. Never state the unsaid line. "
           "This is the second draft: tell the card's `hangs_on` afresh, keep the facts in `must_survive`, "
           "and leave the rest of the record out (chronicler_craft.md, section 3).",
           "",
           "## 1. The scene's record", ""]
    for k in ("where", "turn", "synopsis", "build", "unsaid", "weight", "target", "cites", "note"):
        if scene.record.get(k):
            out.append(f"- **{k}:** {scene.record[k]}")
    out.append(f"- **when:** {scene.when_raw}")
    out += ["", "## 2. The card", ""]
    if not card:
        out.append("(no card: write one in the section's chronicler.toml before drafting)")
    for k, v in card.items():
        if k in ("docs", "background", "exemplars", "pairs") or v in ("", [], None):
            continue
        if isinstance(v, bool):
            v = "yes" if v else "no"
        out.append(f"- **{k}:** {'; '.join(v) if isinstance(v, list) else v}")
    t = target(scene)
    if t:
        out.append(f"- **length:** about {t} words (soft, ±20%)")
    out += ["", "## 3. The papers in play", ""]
    for d in card.get("docs", []):
        out += [doc_block(d, docs[d]) if d in docs else f"### `{d}` (not in the finding aid)", ""]
    if card.get("background"):
        out += ["**Background** (for facts stated in passing):", ""]
        for d in card["background"]:
            dd = docs.get(d, {})
            out.append(f"- `{d}`: {dd.get('title', '?')}. {dd.get('says', '')}")
        out.append("")
    relevant = set(card.get("silences", []))
    inplay = set(card.get("docs", [])) | set(card.get("background", []))
    relevant |= {k for k, s in sil.items() if inplay & set(s.get("witnesses", []))}
    out += ["## 4. Fences", ""]
    prof = book.voices.get(scene.voice, {}).get("profile", "")
    if prof:
        out.append(f"- **The voice:** {prof}")
    out.append(f"- **Unsaid:** {scene.record.get('unsaid', '(none given)')}")
    if not card.get("frame"):
        out.append("- **The 2026 room** does not show here (CR-107 R7).")
    for k in sorted(relevant):
        s = sil[k]
        out.append(f"- **Silence `{k}`:** {s['question']} ({s['canon']}). Circle it if needed; never settle it.")
    out += ["", "## 5. Already on the page, or soon", ""]
    for x in card.get("already_dramatized", []) or ["(nothing listed)"]:
        out.append(f"- {x}")
    out += ["", "## 6. The text before", "", text_before(book, scene, before), "",
            "## 7. The scene after", "", text_after(book, scene), ""]
    out += ["## 8. The method", "", craft_sections(book.ms), ""]
    for ex in card.get("exemplars", []):
        e = book.scene(ex)
        if e is not None and e.prose.strip():
            out += [f"## Exemplar: {e.ref} (status {e.status})", "", e.prose.strip(), ""]
    chosen = choose_pairs(book, card, scene)
    if chosen:
        out += ["## 9. Two passages, before and after", "",
                "Learn the step from the first text to the second. Do not borrow their devices.", ""]
        for slug, p in chosen:
            e = book.scene(slug)
            out += [f"### {slug}", "", p["lead"], "", "**Before**", "", p["before"], "",
                    "**After**", "", e.prose.strip() if e else "(the scene is gone)", ""]
    out += ["## After drafting", "",
            "- Run `python3 tools/chronicler.py blind` on the passage (PROCEDURE.md, Chronicler passages, item 9).",
            "- Update the scene's `cites` and set `status: drafted`.",
            "- Enter in the finding aid every new paper, and the wording of every new quotation from an "
            "in-world or analogue paper (`[[doc.quote]]`).",
            "- Run `python3 tools/chronicler.py audit` on the section and give its output to the referee."]
    if findings:
        out += ["", "## Card findings", ""] + [f"- {l.upper()}: {w}: {m}" for l, w, m in findings]
    return "\n".join(out) + "\n"


def cmd_packet(book: Book, key: str, slug: str, out_dir: str, before: int) -> int:
    sec = book.section(key)
    if sec is None:
        print(f"no section '{key}'")
        return 1
    scene = next((s for s in book.chronicler_scenes(sec) if s.id == slug), None)
    if scene is None:
        print(f"no Chronicler scene '{slug}' in {sec.number}")
        return 1
    text = build_packet(book, sec, scene, before)
    if out_dir:
        d = Path(out_dir)
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"packet-{sec.number}-{slug}.md"
        p.write_text(text, encoding="utf-8")
        print(f"wrote {p} ({words(text)} words)")
    else:
        print(text)
    return 0


# ---------------------------------------------------------------- the blind reader
READER = """You are an experienced reader of literary historical fiction, reading for pleasure. Read one file, {file}, whole, and open nothing else: no other file, no project documents, no search, no web. Your answer must rest on this file alone.

It holds {n} excerpts from one long alternate-history novel. In all of them the narrator is a historian working from old papers. They are in random order, not the order of the book. The note in square brackets before each one is what a reader has just read before it; it is there for orientation and you do not judge it.

Read each passage as a reader who has bought the novel, not as an editor. Notice honestly where your attention holds and where you begin to skim. Do not judge historical accuracy.

Report, for each passage:
- a score from 1 (I would skip this) to 10 (I would read it twice), using the whole range, no more than two passages with the same score;
- the first words of the place where you began to skim, quoted in at most eight words, or "held throughout";
- one short sentence on why;
- in one sentence, what the passage is about as a whole, or "several separate things" if that is how it reads.

Then give one ranking of all of them, from the one you would most gladly read to the one you would most readily skip, as a comma-separated list of numbers with no ties. Return only that.
"""


def words_before(book: Book, scene, limit: int = 110) -> str:
    """The end of the scene before, without its name: the reader is told nothing but the text."""
    for s in reversed(book.order[:book.order.index(scene)]):
        if s.prose.strip():
            ws = s.prose.split()
            return ("… " if len(ws) > limit else "") + " ".join(ws[-limit:])
    return "nothing; the book opens here"


def build_blind(book: Book, scene, seed: int = 1) -> tuple:
    """One reader's packet: the new passage among known ones. Returns (packet, key)."""
    pairs = load_pairs(book.ms)
    items = [("NEW", scene, scene.prose.strip())]
    for ref in BLIND_ANCHORS:
        slug, version = ref.split(":")
        s = book.scene(slug)
        if s is None or slug == scene.id or (version == "before" and slug not in pairs):
            continue
        items.append((ref, s, pairs[slug]["before"] if version == "before" else s.prose.strip()))
    random.Random(f"{scene.id}-{seed}").shuffle(items)
    out, key = [], []
    for n, (ref, s, prose) in enumerate(items, 1):
        out.append(f"## Passage {n}\n\n[What the reader has just read: {words_before(book, s)}]\n\n{prose}\n")
        key.append(f"{n} = {ref}{' (' + scene.id + ')' if ref == 'NEW' else ''}")
    return "\n".join(out), key


def cmd_blind(book: Book, key: str, slug: str, out_dir: str) -> int:
    sec = book.section(key)
    scene = next((s for s in book.chronicler_scenes(sec) if s.id == slug), None) if sec else None
    if scene is None or not scene.prose.strip():
        print(f"no drafted Chronicler scene '{slug}' in '{key}'")
        return 1
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    for seed in (1, 2):
        text, k = build_blind(book, scene, seed)
        f = d / f"reader-{seed}.md"
        f.write_text(text, encoding="utf-8")
        print(f"== reader {seed}: {f}\nkey (never shown to the reader): {'; '.join(k)}\n")
    print("== the prompt, once per reader, each in a fresh context\n")
    print(READER.format(file=d / "reader-N.md", n=len(k)))
    return 0


# ---------------------------------------------------------------- audit

def year_range(scene):
    if scene.start is None:
        return None
    return scene.start[0], (scene.end[0] if scene.end else 9999)


def rhythm(text: str, targets: dict) -> list:
    """The voice file's sentence rhythm for one passage: a reading aid; the bands are the section's."""
    paras = [sentences(p) for p in paragraphs(text)]
    lens = [[len(s.split()) for s in ss] for ss in paras]
    flat = [n for ls in lens for n in ls]
    if not flat:
        return []
    w = sum(flat)

    def band(key, value, fmt="{:.0f}", unit=""):
        b = targets.get(key)
        return fmt.format(value) + unit + (f" (band {b[0]}-{b[1]}{unit})" if b else "")

    over = sum(n > 40 for n in flat)
    line = (f"**Rhythm:** {len(flat)} sentences; mean length {band('sent_len_mean', w / len(flat), '{:.1f}')}; "
            f"over 40 words {band('share_sent_over_40w_%', 100 * over / len(flat), unit='%')}; "
            f"under 8 words {band('share_sent_under_8w_%', 100 * sum(n < 8 for n in flat) / len(flat), unit='%')}; "
            f"semicolons per 1,000 words {band('semicolons_per_1k', 1000 * text.count(';') / w, '{:.1f}')}. "
            "One passage moves these a lot; the bands are the section's (voice_check.py).")
    flags = []
    for i, ls in enumerate(lens, 1):
        if ls and ls[0] > 40:
            flags.append(f"paragraph {i} opens on a {ls[0]}-word sentence")
        if any(a > 40 and b > 40 for a, b in zip(ls, ls[1:])):
            flags.append(f"paragraph {i} has two long sentences back to back")
        if sum(n > 40 for n in ls) > 2:
            flags.append(f"paragraph {i} has {sum(n > 40 for n in ls)} long sentences")
    out = [line]
    if flags:
        out.append("- " + "; ".join(flags))
    return out + [""]


def second_ing(text: str) -> list:
    """Paragraphs whose second sentence opens on an -ing participle; consecutive ones flagged."""
    hits = []
    for i, p in enumerate(paragraphs(text), 1):
        ss = sentences(p)
        m = ING.match(ss[1]) if len(ss) > 1 else None
        if m and m.group(1) not in NOT_PARTICIPLES:
            hits.append((i, ss[1]))
    out = [f"**Second sentences opening on -ing:** {len(hits)}"]
    runs = [f"{a[0]} and {b[0]}" for a, b in zip(hits, hits[1:]) if b[0] == a[0] + 1]
    if runs:
        out[0] += f" (consecutive: paragraphs {', '.join(runs)})"
    out += [f"- {i}: {s[:160]}" for i, s in hits]
    return out + [""]


def archive_mentions(text: str) -> list:
    return [s for s in sentences(text) if ARCHIVE.search(s)]


def audit_scene(book: Book, scene, card: dict, slot=None) -> list:
    docs = book.aid["docs"]
    prose = scene.prose
    own = "\n".join(ln for ln in prose.split("\n") if not ln.startswith(">"))  # his words, not his sources'
    sents = sentences(own)
    w = words(prose)
    out = [f"### {scene.ref} · {w} words" + (f" (target {target(scene)})" if target(scene) else ""), ""]
    out += rhythm(own, book.voices.get(scene.voice, {}).get("targets", {}))
    out += second_ing(own)
    arch = archive_mentions(own)
    note = ""
    if arch and slot and slot != scene.id:
        note = f" (the section's archive slot is `{slot}`)"
    elif arch and not slot:
        note = " (no archive_slot set for this section)"
    out.append(f"**The archive named:** {len(arch)}{note}. Never a bare citation tag; at most about once a "
               "section, where its scale, a material trace or friction gives evidence words alone cannot.")
    out += [f"- {s[:200]}" for s in arch] + [""]
    # Openers: each paragraph's first sentence beside the sentence it follows.
    idx = book.order.index(scene)
    prev_text = next((s.prose for s in reversed(book.order[:idx]) if s.prose.strip()), "")
    prev_last = (sentences(paragraphs(prev_text)[-1]) or [""])[-1] if prev_text else ""
    out += ["**Openers** (does each first sentence hang on the one before it, or stand alone?)", ""]
    for i, p in enumerate(paragraphs(prose)):
        ss = sentences(re.sub(r"^>\s?", "", p, flags=re.M))
        if not ss:
            continue
        out.append(f"{i + 1}. after: _{prev_last[-160:]}_")
        out.append(f"   opens: **{ss[0][:220]}**")
        prev_last = ss[-1]
    out.append("")

    def listing(title, rx, flag=None):
        hits = [s for s in sents if rx.search(s)]
        out.append(f"**{title}:** {len(hits)}" + (f" ({flag})" if flag and hits else ""))
        for s in hits:
            out.append(f"- {s[:200]}")
        out.append("")

    listing("Guesses", GUESS, "each marked, graded and grounded?")
    listing("First person singular", FIRST, "doubt or difference?")
    listing("First person plural", PLURAL, "whose 'we'?")
    listing("Words that shout", SHOUT)
    bare = bare_surnames(prose)
    out.append(f"**Shared surnames standing alone:** {len(bare)}" + (" (use the first name)" if bare else ""))
    out += [f"- {b}" for b in bare] + [""]
    quotes = QUOTE.findall(own) + [ln[1:].strip() for ln in prose.split("\n") if ln.startswith(">")]
    out.append(f"**Quotations:** {len(quotes)}")
    for q in quotes:
        hit = catalogued_quote(q, docs)
        out.append(f"- \"{q[:120]}\" → " + (f"catalogued (`{hit}`)" if hit else "not in the finding aid"))
    out.append("")
    named = named_in(prose, docs)
    on_card = set(card.get("docs", [])) | set(card.get("background", []))
    out.append(f"**Papers the prose names:** {', '.join(named) or 'none'}")
    if card:
        extra = sorted(set(named) - on_card)
        unread = sorted(set(card.get("docs", [])) - set(named))
        if extra:
            out.append(f"- named but not on the card: {', '.join(extra)}")
        if unread:
            out.append(f"- in play on the card but not named in the prose: {', '.join(unread)}")
    slips = []
    for did, d in docs.items():
        maker = d.get("creator", "")
        if re.search(r"dictat|could not write", maker):
            who = re.match(r"([A-Z][\w'’-]+(?: [A-Z][\w'’-]+)*)", maker)
            if who:
                last = who.group(1).split()[-1]
                slips += [s for s in sents if re.search(rf"\b{re.escape(last)}\b[^.]{{0,60}}\b(wrote|writes|written|in his own hand)\b", s)]
    slips = list(dict.fromkeys(slips))
    if slips:
        out.append("- **a maker who dictated is said to write:** " + " | ".join(s[:160] for s in slips))
    standing = {d: docs[d]["standing"] for d in named if d in docs}
    risky = [d for d, st in standing.items() if st in ("real", "analogue")]
    if risky:
        out.append(f"- real or analogue papers: {', '.join(risky)} (check every line attributed to them)")
    out.append("")
    yr = year_range(scene)
    if yr:
        far = [s for s in sents if any(not yr[0] <= int(y) <= yr[1] for y in YEAR.findall(s))]
        out.append(f"**Years outside the scene's span {scene.when_raw}:** {len(far)}. Welcome for provenance, later "
                   "testimony, or a deliberate echo or freeze; cut only where one leaks an upcoming scene's tension, "
                   "steals a reserved beat or gives a hindsight verdict.")
        for s in far:
            out.append(f"- {s[:200]}")
        out.append("")
    nums = [s for s in sents if MONEY.search(s) and not YEAR.fullmatch(MONEY.search(s).group(0))]
    nums = [s for s in nums if re.search(r"(\$|£|\d|hundred|thousand|million|percent|dollars?|pounds?|pesos?|reales|shillings?)", s, re.I)
            and not all(YEAR.fullmatch(x) for x in re.findall(r"\b\d[\d,.]*\b", s) if x)]
    out.append(f"**Numbers:** {len(nums)} (each beside a number of its own time?)")
    for s in nums:
        out.append(f"- {s[:200]}")
    out.append("")
    ww = len(WASWERE.findall(own))
    out.append(f"**was / were:** {ww} in {w} words" + (f" (one in {w // ww})" if ww else "") +
               "; Schrag's reading aid is one in eighty or fewer.")
    out.append("")
    return out


def cmd_audit(book: Book, key: str, slug: str | None) -> int:
    sec = book.section(key)
    if sec is None:
        print(f"no section '{key}'")
        return 1
    findings = []
    cards = check_cards(book, sec, findings)
    slot = book.sidecar(sec, findings).get("archive_slot")
    scenes = [s for s in book.chronicler_scenes(sec) if s.prose.strip() and (slug is None or s.id == slug)]
    if not scenes:
        print("no drafted Chronicler scene to audit")
        return 1
    print(f"## Chronicler audit: {sec.label}\n")
    print("Material for the referee (manuscript/style/chronicler_craft.md, section 6). It decides nothing.\n")
    for s in scenes:
        print("\n".join(audit_scene(book, s, cards.get(s.id, {}), slot)))
    return 0


# ---------------------------------------------------------------- sheet (G2) and thread (G4)

REFEREE = [
    "Would each paper exist, made by that maker for that audience in that year?",
    "Would it survive, and reach the archive where the Chronicler reads it?",
    "Whose voice does it carry? Do the less powerful appear only through the papers of the powerful, as they would?",
    "Is it consistent with the finding aid and with what the manuscript has already printed?",
    "Is any real detail used as fact that the sources dispute?",
    "Is anything out of the scene's span, or reserved for a later passage?",
    "Do the papers in play fit the length?",
]


def sheet(book: Book, sec, only: str | None = None) -> str:
    """The record sheet for G2: per Chronicler scene, the question and the record, with what is still open."""
    findings = []
    cards = check_cards(book, sec, findings)
    docs, sil = book.aid["docs"], book.aid["silences"]
    out = [f"# {sec.number}: the Chronicler's record (G2)", "",
           "For each Chronicler passage: the question (G1), then the papers it reads, who made them and why, "
           "what they say and leave out. In-world papers become canon once printed; the open fields are yours to decide.", ""]
    for s in book.chronicler_scenes(sec):
        if only and s.id != only:
            continue
        c = cards.get(s.id)
        out += [f"## {s.id} ({s.when_raw}, {target(s) or '?'} words, {s.status})", ""]
        if not c:
            out += ["No card yet.", ""]
            continue
        for k in ("job", "question", "lens", "foil", "stops_on"):
            if c.get(k):
                out.append(f"- **{k}:** {c[k]}")
        out += ["", "| paper | standing | made by, for whom | says | leaves out | use |", "|---|---|---|---|---|---|"]
        open_fields = []
        for use, ids in (("in play", c.get("docs", [])), ("background", c.get("background", []))):
            for d in ids:
                e = docs.get(d)
                if e is None:
                    out.append(f"| `{d}` | not in the finding aid | | | | {use} |")
                    continue
                maker = ", for ".join(x for x in (e.get("creator", ""), e.get("audience", "")) if x)
                out.append(f"| {e.get('title', d)} | {e.get('standing', '')} | {maker} | {e.get('says', '')} | "
                           f"{e.get('omits', '')} | {use} |")
                if use == "in play":
                    gaps = [k for k in ("agenda", "held", "credibility") if not e.get(k)]
                    if e.get("standing") == "analogue" and not e.get("differs"):
                        gaps.append("differs")
                    if gaps:
                        open_fields.append(f"`{d}`: {', '.join(gaps)}")
        out.append("")
        for k in ("collision", "limit"):
            if c.get(k):
                out.append(f"- **{k}:** {c[k]}")
        rel = set(c.get("silences", [])) | {k for k, v in sil.items()
                                           if set(c.get("docs", [])) & set(v.get("witnesses", []))}
        for k in sorted(rel):
            out.append(f"- **silence `{k}`:** {sil[k]['question']} ({sil[k]['canon']})")
        if open_fields:
            out += ["", "**Open in the finding aid:** " + "; ".join(open_fields)]
        out.append("")
    out += ["## The referee's check of the record", ""] + [f"- [ ] {q}" for q in REFEREE]
    if only:
        findings = [f for f in findings if f"[{only}]" in f[1]]
    if findings:
        out += ["", "## Card findings", ""] + [f"- {l.upper()}: {w}: {m}" for l, w, m in findings]
    return "\n".join(out) + "\n"


def thread(book: Book, key: str):
    """Sections of a movement (key '1.1') or one section (key '1.1.3'), in reading order."""
    sec = book.section(key)
    if sec is not None and sec.number == key:
        return [sec]
    movs = [x.movement for x in book.sections if x.number.startswith(key + ".")]
    if not movs:
        return []
    return [x for x in book.sections if any(x.movement is m for m in movs)]


def cmd_sheet(book: Book, key: str, slug: str | None) -> int:
    sec = book.section(key)
    if sec is None:
        print(f"no section '{key}'")
        return 1
    print(sheet(book, sec, slug))
    return 0


def cmd_thread(book: Book, key: str) -> int:
    secs = thread(book, key)
    if not secs:
        print(f"no section or movement '{key}'")
        return 1
    print(f"# The Chronicler alone: {key}\n")
    print("Read straight through, as a short history. Drift shows here: summary creeping in, a phrase "
          "coming back, the same opening move twice running.\n")
    total, tally = 0, []
    for sec in secs:
        named = 0
        for s in book.chronicler_scenes(sec):
            if not s.prose.strip():
                print(f"## {s.ref} ({s.when_raw}): not drafted\n")
                continue
            total += s.words
            n = len(archive_mentions(s.prose))
            named += n
            print(f"## {s.ref} ({s.when_raw}, {s.words} words{f', the archive named {n}x' if n else ''})\n\n"
                  f"{s.prose.strip()}\n")
        tally.append(f"{sec.number} {named}")
    print(f"*{total} words of the Chronicler. The archive named, by section: {', '.join(tally)}.*")
    return 0


# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ms", default=str(MS), help="the manuscript folder (default: manuscript/)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("catalog", help="check the finding aid and map every `cites` line")
    c.add_argument("--uses", action="store_true", help="print each clause and its papers")
    c = sub.add_parser("cards", help="check a section's cards and print its Chronicler thread")
    c.add_argument("section")
    c = sub.add_parser("packet", help="write the drafting packet for one Chronicler scene")
    c.add_argument("section")
    c.add_argument("scene")
    c.add_argument("--out", default="", help="folder for the packet (default: print it)")
    c.add_argument("--before", type=int, default=600, help="words of the text before (default 600)")
    c = sub.add_parser("blind", help="write two blind readers' packets for one drafted passage")
    c.add_argument("section")
    c.add_argument("scene")
    c.add_argument("--out", default="/tmp/blind", help="folder for the packets, outside the repo (default /tmp/blind)")
    c = sub.add_parser("audit", help="print the review material for a section's Chronicler scenes")
    c.add_argument("section")
    c.add_argument("scene", nargs="?")
    c = sub.add_parser("sheet", help="print the record sheet for G2")
    c.add_argument("section")
    c.add_argument("scene", nargs="?")
    c = sub.add_parser("thread", help="print a movement's or a section's Chronicler passages alone")
    c.add_argument("key", help="a movement ('1.1') or a section ('1.1.3')")
    a = ap.parse_args(argv)
    book = Book(Path(a.ms))
    if a.cmd == "catalog":
        return cmd_catalog(book, a.uses)
    if a.cmd == "cards":
        return cmd_cards(book, a.section)
    if a.cmd == "packet":
        return cmd_packet(book, a.section, a.scene, a.out, a.before)
    if a.cmd == "blind":
        return cmd_blind(book, a.section, a.scene, a.out)
    if a.cmd == "sheet":
        return cmd_sheet(book, a.section, a.scene)
    if a.cmd == "thread":
        return cmd_thread(book, a.key)
    return cmd_audit(book, a.section, a.scene)


if __name__ == "__main__":
    sys.exit(main())
