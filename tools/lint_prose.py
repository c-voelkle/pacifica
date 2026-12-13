#!/usr/bin/env python3
"""
lint_prose.py — Layer-aware, quote-aware, date-aware mechanical prose linter for Pacifica.

Single source of truth: manuscript/style/prose_rules.toml.
Features:
- Native support for manuscript chapter files (`+++` TOML frontmatter, `§ <slug> · <voice> · <when>`
  scene lines, multiline `<!-- ... -->` scene records, and `unsaid:` subtext leak checks), plus
  legacy `<!-- layer: ... -->`, `<!-- year: YYYY -->`, and `<!-- subtext: ... -->` markers.
- Quote-aware narration vs. dialogue separation (banned adverbs never fire inside dialogue).
- Inline suppressions with required reason: `<!-- lint-ok: <rule> "<reason>" -->` (counted in report).
- Subtext leak checking with stemming + irregular inflections.
- Enforces S01–S20 (including S14 adverbial speech tags, S15 tourist foreign filler,
  S16 summary transitions, S17 polysyndeton runs).
- Exact 1-based line numbers, timeless-present narration review queue, and scene closing-lines
  table with opening-vs.-closing callback overlap detection.

Usage:
    python tools/lint_prose.py <file1.md> [file2.md ...]
    python tools/lint_prose.py --year 1844 <file.md>
    python tools/lint_prose.py --json <file.md>
    python tools/lint_prose.py --strict <file.md>
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import tomllib
from pathlib import Path
from typing import Any


RULES_PATH = Path(__file__).resolve().parent.parent / "manuscript" / "style" / "prose_rules.toml"

LAYER_TAG_RE = re.compile(r"<!--\s*layer:\s*(pov|chronicler|document)\s*-->", re.IGNORECASE)
YEAR_TAG_RE = re.compile(r"<!--\s*year:\s*(\d{4})\s*-->", re.IGNORECASE)
SUBTEXT_TAG_RE = re.compile(r"<!--\s*subtext:\s*(.+?)\s*-->", re.IGNORECASE)
LINT_OK_TAG_RE = re.compile(r'<!--\s*lint-ok:\s*([a-z0-9_]+)\s+"([^"]+)"\s*-->', re.IGNORECASE)
SCENE_LINE_RE = re.compile(r"^§\s*([^·\n]+?)\s*·\s*([^·\n]+?)\s*·\s*(.+?)\s*$")
UNSAID_RECORD_RE = re.compile(r"^unsaid:\s*(.+)$", re.IGNORECASE)

WORD_RE = re.compile(r"\b[A-Za-z][A-Za-z'-]*\b")
ABSTRACT_SUFFIX_RE = re.compile(r"\b([a-z]{4,}(?:tion|sion|ity|ness|ment)s?)\b", re.IGNORECASE)

# --- S01: Negative parallelism (high-precision Tier B tripwire) ---
NOT_BUT_EXPLICIT_RE = re.compile(
    r"\b(?:not\s+(?:just|only|merely)\s+[^.!?;:\n]{1,50},?\s+but\b"
    r"|not\s+because\s+[^.!?;:\n]{1,50},?\s+but\b"
    r"|no\s+mere\s+[^.!?;:\n]{1,45},?\s+but\b"
    r"|(?:(?:was|were|is|are)\s+never|had\s+never\s+been)\s+[^.!?;:\n]{1,55};\s*(?:it|this|that|they)\s+(?:was|were|is|are)\b"
    r"|it\s+(?:(?:was|is)\s+(?:not|never)|wasn't|isn't)\s+[^.!?;:\n]{1,45}[,;]\s*it\s+(?:was|is)\b"
    r"|where\s+others\s+saw\b)",
    re.IGNORECASE,
)
NOT_BUT_COPULA_RE = re.compile(
    r"\b(?:(?:was|were|is|are)\s+(?:not|never)|wasn't|weren't|isn't|aren't)\s+(?:a\s+|an\s+|the\s+|about\s+)?"
    r"([a-z][a-z'-]*(?:\s+[a-z'-]+){0,3}),?\s+but\s+"
    r"(?:only\s+|simply\s+|rather\s+)?(?:a\s+|an\s+|the\s+|about\s+)?([a-z][a-z'-]*)\b",
    re.IGNORECASE,
)
NOT_BUT_CONCESSION_X = {
    "prepared", "gone", "taken", "ready", "able", "willing", "sure", "certain", "allowed",
    "permitted", "to", "much", "many", "long", "far", "yet", "always", "often", "alone",
    "enough", "here", "there", "done", "finished", "found", "seen", "heard", "known", "born",
    "left", "lost", "paid", "sent", "told", "given", "made", "kept", "held", "used", "called",
    "named", "built", "closed", "open", "free", "safe", "clear", "well", "ill", "sick", "dead",
    "alive", "present", "absent", "then", "so", "very", "too", "quite", "even", "still", "now",
    "at", "in", "on", "by", "for", "from", "with", "of", "under", "over", "within", "without",
    "near", "close", "likely", "unlikely", "worth", "good", "bad", "large", "small", "big",
    "great", "high", "low", "old", "young", "new", "hot", "cold", "warm", "cool", "wet", "dry",
    "dark", "light", "heavy", "strong", "weak", "fast", "slow", "rich", "poor", "full", "empty",
    "easy", "hard", "difficult", "possible", "impossible", "necessary", "true", "false", "right",
    "wrong", "only", "just", "merely", "because", "invoking", "trying", "going", "coming",
}
NOT_BUT_CLAUSE_Y = {
    "he", "she", "they", "we", "i", "it", "there", "then", "soon", "still", "now", "when",
    "while", "if", "as", "because", "though", "although", "had", "has", "have", "did", "do",
    "does", "was", "were", "is", "are", "could", "would", "should", "might", "must", "can",
    "will", "may", "ran", "went", "came", "returned", "kept", "made", "took", "gave", "left",
    "stood", "sat", "seemed", "looked", "felt", "found", "saw", "heard", "knew", "told", "said",
    "asked", "to", "in", "on", "at", "by", "for", "from", "with",
}
NO_BUT_STAGING_RE = re.compile(
    r"\b(?:was|were|is|are|held|showed|felt|offered|bore|carried|left)\s+no\s+(?:mere\s+)?"
    r"([a-z][a-z'-]{2,}(?:\s+[a-z'-]+){0,3}),\s+but\s+"
    r"(?:only\s+|simply\s+|rather\s+)?(?:a\s+|an\s+|the\s+)?([a-z][a-z'-]{2,})\b",
    re.IGNORECASE,
)
NO_BUT_SAFE_X = {
    "choice", "alternative", "option", "recourse", "way", "means", "other", "one", "body",
    "man", "woman", "person", "fool", "stranger", "doubt", "wonder", "matter", "longer",
    "more", "less", "time", "room", "use", "need", "reason", "sense", "harm", "good",
    "trouble", "difficulty", "question", "sign", "trace", "word", "sound", "answer", "reply",
    "news", "money", "water", "wind", "rain", "food", "land", "house", "horse", "ship", "boat",
    "wind", "sail", "cargo", "trade", "silver", "gold", "men", "soldiers", "horses",
}

# 2. "less X than Y" — exclude concrete/measurable quantities and plain comparative adjectives
CONCRETE_QUANTITIES = {
    "water", "rain", "snow", "money", "gold", "silver", "coin", "time", "pay", "beef", "meat",
    "grass", "hay", "powder", "lead", "flour", "wood", "timber", "weight", "land", "grain",
    "wheat", "salt", "wine", "whiskey", "rum", "men", "soldiers", "horses", "mules", "cattle",
    "oxen", "sheep", "miles", "leagues", "varas", "yards", "feet", "days", "hours", "weeks",
    "months", "years", "half", "quarter", "third", "ten", "twenty", "thirty", "fifty", "hundred",
    "dust", "ore", "coal", "oil", "steam", "iron", "steel", "cloth", "hides", "tallow", "sugar",
    "work", "room", "space", "light", "heat", "cold", "wind", "smoke", "noise", "sound", "food",
    "bread", "coffee", "tea", "paper", "ink", "cash", "credit", "debt", "rent", "tax", "revenue",
}
LESS_THAN_SKIP_X = {
    "or", "and", "so", "very", "too", "far", "much", "even", "still", "quite", "rather", "almost",
    "about", "nearly", "merely", "simply", "only", "common", "clear", "likely", "certain",
    "severe", "rapid", "easy", "hard", "heavy", "high", "low", "wide", "deep", "long", "short",
    "old", "young", "rich", "poor", "warm", "hot", "cool", "wet", "dry", "good", "bad", "great",
    "small", "large", "big", "full", "empty", "safe", "free", "open", "close", "near", "fast",
    "slow", "sharp", "dull", "bright", "dark", "quiet", "loud", "thick", "thin", "broad",
    "narrow", "rough", "smooth", "firm", "soft", "sweet", "bitter", "clean", "dirty", "plain",
    "fair", "rare", "scarce", "dense", "strict", "stern", "harsh", "mild", "gentle", "fierce",
    "brave", "bold", "wise", "true", "false", "real", "pure", "fresh", "raw", "ripe", "wild",
    "tame", "civil", "able", "ready", "sure", "fond", "glad", "proud", "keen", "eager", "apt",
    "fit", "due", "worth", "known", "given", "used", "made", "paid", "strong", "weak",
}
LESS_THAN_ADJ_SUFFIXES = (
    "ed", "ing", "ful", "less", "ous", "ive", "able", "ible", "ic", "al", "ary", "ory",
    "ish", "ly", "ant", "ent",
)
LESS_THAN_SKIP_Y = {
    "when", "where", "while", "what", "which", "who", "how", "if", "as", "it", "he", "she",
    "they", "we", "you", "i", "there", "here", "before", "ever", "usual", "expected",
    "necessary", "needed", "possible", "in", "at", "on", "by", "for", "from", "with", "to",
    "of", "that", "those", "these", "one", "two", "three", "four", "five", "ten", "twenty",
    "fifty", "hundred", "half", "quarter", "not", "normal",
}
LESS_THAN_RE = re.compile(
    r"\bless\s+(a\s+|an\s+)?([a-z][a-z'-]*)(?:\s+[a-z'-]+){0,2}\s+than\s+(?:a\s+|an\s+)?([a-z][a-z'-]*)\b",
    re.IGNORECASE,
)
RHETORICAL_NO_RE = re.compile(r"\?\s+No\.\s+[A-Z]")

# 3. Two-sentence negative parallelism (case-sensitive for proper names)
TWO_SENT_COPULA_RE = re.compile(
    r"\b(It|This|That|He|She|They|There|Nobody|No\s+one|None)\s+"
    r"(was|were|is|are|had\s+been|wasn't|weren't|isn't|aren't)\s+"
    r"(not|never)?\b[^.!?]{1,70}\.\s+"
    r"(It|This|That|He|She|They|There)\s+(was|were|is|are)\s+([a-z][a-z'-]*)\b"
)
TWO_SENT_ORDINARY_PRED = {
    "tired", "hungry", "cold", "wet", "late", "early", "dark", "quiet", "alone", "ready",
    "gone", "here", "there", "back", "done", "asleep", "awake", "sick", "ill", "dead", "alive",
    "old", "young", "tall", "small", "big", "far", "near", "fine", "well", "still", "silent",
    "empty", "full", "open", "closed", "dry", "hot", "warm", "cool", "too", "very", "so",
    "almost", "nearly", "already", "only", "just", "now", "then", "not", "never",
}
TWO_SENT_VERB_ECHO_RE = re.compile(
    r"\b(?:[A-Z][a-z]+|He|She|They|We|I)\s+(?:did\s+(?:not|never)|didn't|never)\s+([a-z]{3,})\b"
    r"([^.!?]{0,70})\.\s+"
    r"(?:[A-Z][a-z]+|He|She|They|We|I)\s+([a-z]{3,})\b([^.!?]{0,70})"
)
TWO_SENT_NEG_SUBJ_RE = re.compile(
    r"\b(?:Nobody|No\s+one|Neither|None(?:\s+of\s+them)?)\s+([a-z]{3,})\b"
    r"([^.!?]{0,70})\.\s+"
    r"(?:They|He|She|[A-Z][a-z]+)\s+([a-z]{3,})\b([^.!?]{0,70})"
)
ITINERARY_MOTION_VERBS = {
    "go", "went", "ride", "rode", "sail", "sailed", "travel", "traveled", "travelled",
    "march", "marched", "walk", "walked", "head", "headed", "move", "moved", "drive", "drove",
    "journey", "journeyed", "return", "returned", "camp", "camped", "stop", "stopped",
    "stay", "stayed", "live", "lived", "sleep", "slept", "eat", "ate", "land", "landed",
    "anchor", "anchored", "turn", "turned", "pass", "passed", "cross", "crossed",
}
ITINERARY_PLACE_RE = re.compile(
    r"\b(?:to|for|into|toward|towards|at|in|by|through|via|past|from)\s+(?:the\s+)?[A-Z][a-z]+\b"
)

# --- S03: Colon reveals, cleft drumrolls ---
COLON_REVEAL_TEMPLATE_RE = re.compile(
    r"\b(?:"
    r"(?:only\s+one|one|a\s+single|the\s+(?:only|single|real|true|hard|plain|simple|ugly|bitter|quiet|central|essential|final|whole|sole))\s+"
    r"(?:thing|way|truth|answer|lesson|rule|fact|word|problem|question|reason|choice|price|cost|trouble|difficulty|catch|secret|point|difference|danger|risk|outcome|result|solution|option|conclusion|irony|paradox|tragedy|certainty|verdict|flaw|mistake|fault)"
    r"[^.!?;:\n]{0,40}"
    r"|the\s+(?:truth|answer|lesson|rule|problem|question|reason|trouble|catch|secret|point|difference|irony|verdict|choice|price|cost|fact|reality|outcome|result)\s+"
    r"(?:was|is|remained|proved|became|lay|came)[^.!?;:\n]{0,30}"
    r"|(?:one\s+thing|the\s+truth|the\s+answer|the\s+lesson|the\s+rule|only\s+one|one\s+fact|one\s+word|this\s+much)"
    r")\s*:\s+([^.!?\n]{2,140})",
    re.IGNORECASE,
)
COLON_THIS_REVEAL_RE = re.compile(
    r"\b(?:to|was|were|is|are|only|simply|merely|just|at|like|as|of|with|by)\s+this\s*:\s+([^.!?\n]{2,140})",
    re.IGNORECASE,
)
CLEFT_DRUMROLL_RE = re.compile(
    r"\bWhat\s+(?:he|she|they|[A-Z][a-z]+)\s+"
    r"(?:noticed|saw|felt|knew|heard|remembered|feared|wanted)\s+was\b"
)

# --- S05: Hedged emotions (lexicon only, no -ness/-ity suffix fallback) ---
EMOTION_STATE_NOUNS = {
    "relief", "grief", "pride", "anger", "fear", "pity", "shame", "joy", "affection", "fondness",
    "sadness", "regret", "admiration", "respect", "reverence", "mercy", "warmth", "kindness",
    "guilt", "panic", "dread", "envy", "triumph", "despair", "amusement", "gratitude", "love",
    "hatred", "awe", "tenderness", "terror", "rage", "sorrow", "peace", "calm", "calmness", "hope",
    "doubt", "wonder", "comfort", "melancholy", "nostalgia", "longing", "bitterness", "contempt",
    "satisfaction", "unease", "apprehension", "resignation", "defiance", "remorse",
    "sympathy", "compassion", "humiliation", "embarrassment", "vulnerability", "certainty",
    "hesitation", "reluctance", "devotion", "loyalty", "distress", "fury",
    "anxiety", "anguish", "agony", "alarm", "annoyance", "apathy", "arrogance", "astonishment",
    "bewilderment", "boredom", "chagrin", "confidence", "confusion", "consternation", "contentment",
    "courage", "cruelty", "curiosity",
    "delight", "dejection", "depression", "derision", "desire", "determination", "disappointment",
    "disbelief", "discomfort", "disdain", "disgust", "dismay", "distrust", "ecstasy", "elation",
    "empathy", "emptiness", "euphoria", "exasperation", "excitement", "exhaustion", "exhilaration",
    "exultation", "fatigue", "forbearance", "frustration", "gladness", "glee", "gloom",
    "gratification", "happiness", "heartache", "helplessness", "hopelessness", "horror",
    "hostility", "humility", "impatience", "indifference", "indignation", "insecurity",
    "irritation", "jealousy", "loathing", "loneliness", "malice", "mirth", "misery",
    "mistrust", "mortification", "nervousness", "numbness", "outrage", "pain", "passion",
    "patience", "perplexity", "pleasure", "rancor", "rancour", "repulsion", "resentment",
    "resolve", "restlessness", "revulsion", "scorn", "serenity", "shock", "solemnity", "spite",
    "stillness", "surprise", "suspicion", "tension", "trepidation", "trust", "uneasiness",
    "unhappiness", "urgency", "vengeance", "vexation", "vindication", "weariness",
    "wistfulness", "worry", "wrath", "yearning",
}
HEDGED_NON_MODIFIERS = {
    "of", "in", "to", "for", "with", "on", "at", "by", "from", "was", "were", "is", "are",
    "had", "has", "have", "his", "her", "their", "its", "my", "our", "your", "and", "or",
    "but", "that", "which", "who", "not", "no", "never", "than", "as", "into", "over", "under",
}
HEDGED_EMOTION_RE = re.compile(
    r"\b("
    r"(?:something|anything)\s+(?:akin\s+to|like|resembling|approaching|close\s+to|near(?:\s+to)?|short\s+of)"
    r"|(?:almost|nearly)\s+a\s+(?:kind|sort|species|semblance|measure)\s+of"
    r"|a\s+(?:(?:vague|faint|odd|strange|curious|quiet|dull|dim|distant|nameless|peculiar|subtle|unfamiliar|mild|slight|thin|cold|small|brief|fleeting|passing|sudden|half-formed)\s+)?"
    r"(?:touch|hint|trace|note|flicker|flash|pang|stab|shadow|shade|tinge|thread|whisper|ghost|measure|degree|kind|sort|species|semblance|suggestion|glimmer|undercurrent|undertone|sliver|shred)\s+of"
    r"|a\s+(?:vague|faint|odd|strange|curious|quiet|dull|dim|distant|nameless|peculiar|subtle|unfamiliar|mild|slight|half-formed)\s+(?:sense|feeling)\s+of"
    r"|some\s+(?:kind|sort|species|measure|degree|semblance|trace|hint|suggestion)\s+of"
    r"|an\s+(?:edge|echo|undercurrent|undertone)\s+of"
    r"|not\s+(?:quite|far\s+from|unlike)"
    r"|(?:akin|close|near|halfway)\s+to"
    r"|(?:bordering|verging)\s+on"
    r"|approaching"
    r"|just\s+short\s+of"
    r"|what\s+(?:might|could|may|would)\s+(?:have\s+been|pass\s+for)"
    r"|what\s+(?:looked|sounded|felt|seemed)\s+(?:like|to\s+be)"
    r"|almost|nearly"
    r")\s+(a\s+|an\s+|the\s+)?([a-z]+)(?:\s+([a-z]+))?\b",
    re.IGNORECASE,
)
HEDGED_MODAL_BEFORE_RE = re.compile(
    r"\b(?:could|would|might|should|can|may|will|shall|to|did|do|does|had|have|has|i|we|you|they)\s+$",
    re.IGNORECASE,
)

# --- S06: Realization beats (case-sensitive proper-name slots, excludes negation & demonstrative "that <noun>") ---
REALIZATION_BEAT_RE = re.compile(
    r"(?<!\bnot\s)(?<!\bnever\s)\b(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+"
    r"(?:(?:suddenly|finally|slowly|quietly)\s+)?"
    r"(understood|realized|recognized|grasped|knew\s+then|knew\s+at\s+once|saw\s+then)\s+"
    r"(that|what|why|how|everything|it\s+all|the\s+truth|at\s+last|in\s+that\s+moment)\b",
    re.IGNORECASE,
)
REALIZATION_DAWNED_RE = re.compile(
    r"\b(?:it\s+(?:suddenly\s+|slowly\s+|finally\s+)?(?:dawned\s+on|hit|struck)\s+"
    r"(?:him|her|them|me|(?-i:[A-Z][a-z]+))\s+(?:that|what|why|how|then|at\s+once|all\s+at\s+once)"
    r"|the\s+(?:truth|meaning|reality|answer|fact|weight|full\s+weight|implication)\s+"
    r"(?:suddenly\s+|slowly\s+|finally\s+)?dawned\s+on\s+(?:him|her|them|me|(?-i:[A-Z][a-z]+)))\b",
    re.IGNORECASE,
)
REALIZATION_GRASPED_OBJ_RE = re.compile(
    r"(?<!\bnot\s)(?<!\bnever\s)\b(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+"
    r"(?:(?:suddenly|finally|slowly|at\s+last|at\s+once)\s+)?grasped\s+"
    r"(?:the\s+(?:[a-z'-]+\s+){0,2}|(?:his|her|their|(?-i:[A-Z][a-z]+)'s)\s+(?:[a-z'-]+\s+){0,1})?"
    r"(?:meaning|truth|point|sense|weight|import|purpose|intent|intention|motive|plan|scheme|"
    r"trick|trap|fraud|game|stakes|cost|price|scale|scope|depth|shape|nature|logic|pattern|lesson|"
    r"reality|irony|implication|implications|consequence|consequences|significance|gravity|"
    r"danger|risk|reason|answer|secret|lie|deception|betrayal|bargain|terms|math|arithmetic|"
    r"whole\s+of\s+it|full\s+measure|extent)\b",
    re.IGNORECASE,
)
REALIZATION_ONLY_THEN_RE = re.compile(
    r"\bOnly\s+then\s+did\s+(?:he|she|they|I|we|(?-i:[A-Z][a-z]+))\s+"
    r"(?:see|understand|realize|know|grasp|recognize|comprehend|perceive)\b",
    re.IGNORECASE,
)
DEMONSTRATIVE_CONCRETE_AFTER_THAT_RE = re.compile(
    r"^\s+(?:young\s+|old\s+|little\s+|small\s+|tall\s+|dark\s+|pale\s+|strange\s+|familiar\s+)?"
    r"(?:man|woman|boy|girl|face|voice|noise|sound|smell|scent|step|footstep|hand|look|tone|"
    r"horse|ship|boat|road|trail|house|room|door|sign|mark|writing|letter|name|word|tune|song|"
    r"cry|call|light|shadow|shape|figure|spot|place|hill|tree|bird|dog|fellow|gentleman|lady|"
    r"priest|clerk|soldier|captain|sailor|rider|stranger)\b"
    r"(?:\s*[.,;!?]|\s+(?:partaking|coming|going|standing|sitting|lying|hanging|moving|running|walking|who|which|from|in|on|at|with|of)\b)",
    re.IGNORECASE,
)

# --- S07: Commentary participial tails (split interpretive vs. physical/factual + appositive/absolute) ---
PARTICIPLE_INTERPRETIVE_RE = re.compile(
    r",\s+(?:underscoring|highlighting|emphasizing|signaling|signalling|betraying|"
    r"confirming|cementing|reminding|suggesting|proving|revealing|sealing|"
    r"illustrating|demonstrating|exposing|crystallizing|encapsulating|reinforcing|"
    r"validating|affirming|foreshadowing|heralding|mirroring)\s+[^.!?]{2,110}[.!?]$"
)
PARTICIPLE_OVERLOADED_RE = re.compile(
    r",\s+(making|leaving|turning|sending|casting|allowing|letting|forcing|marking|"
    r"showing|ensuring|echoing|reflecting|threatening|promising)\s+([^.!?]{2,110})[.!?]$"
)
PARTICIPLE_PHYSICAL_SKIP_RE = re.compile(
    r"^(?:up\s+to\b|his\s+face\b|her\s+face\b|its\s+head\b|his\s+head\b|her\s+head\b|"
    r"away\b|back\b|to\s+(?:Mr|Mrs|Ms|Dr|Don|Doña|Captain|Governor|General|(?-i:[A-Z][a-z]+))\b|"
    r"out\s+every\b|out\s+(?:about|nearly|some|\d+)\b|"
    r"(?-i:[A-Z][a-z]+)(?:\s+(?:on|in|at|by|for|before|after|January|February|March|April|May|June|July|August|September|October|November|December)\b|\s*$)|"
    r"the\s+(?:land|road|ship|port|harbor|harbour|town|city|house|room|camp|valley|coast|bay|arms|deck|shore|island|village|fort|state|county|province)\s+(?:on|behind|bare|unrepresented|at|in|to|for|empty\s+of\s+troops)\b|"
    r"it\s+self-supporting\b|them\s+(?:slide|drop|fall|go|run|pass|out|in)\b|"
    r"off\s+the\s+(?:canyon|hills|walls|cliffs)\b)",
    re.IGNORECASE,
)
PARTICIPLE_EVAL_FRAME_RE = re.compile(
    r"\b(?:it\s+(?:clear|plain|obvious|impossible|inevitable|certain|evident|abundantly\s+clear)|"
    r"no\s+doubt|nothing\s+but|only\s+a\s+(?:heavy|quiet|hollow|cold|bitter|long|deep)|"
    r"behind\s+a\s+(?:silence|stillness|quiet|void|weight|sense|feeling|shadow|echo|chill|wound|scar|legacy|memory)|"
    r"(?:him|her|them)\s+(?:to\s+)?(?:wonder|wondering|realize|understand|confront|face|reckon|feel|aware|conscious|uncertain|unsure|shaken|hollow|empty|speechless)|"
    r"(?:sink|settle|hang|linger)\s+(?:in|over|between|heavy|thick)|"
    r"a\s+(?:chill|shiver|shudder|jolt|wave|ripple|message|signal|warning|shadow|pall|doubt|long\s+shadow|turning\s+point|mockery|statement)|"
    r"the\s+(?:end|beginning|dawn|close|passing|weight|silence|tension|irony|truth|meaning|cost|price|burden|legacy|memory|fragility|futility|inevitability|finality|distance|gulf|reckoning|betrayal|surrender)|"
    r"to\s+(?:undo|unravel|shatter|destroy|expose|consume|swallow|erase|haunt|outlast|outlive|reshape)|"
    r"no\s+(?:sign|trace|hint|fear|mercy|emotion|weakness|regret|remorse|hesitation|doubt)|"
    r"that\s+(?:nothing|no\s+one|nobody|the\s+(?:truth|past|future|silence|war|treaty|peace|truce)))\b",
    re.IGNORECASE,
)
PARTICIPLE_APPOSITIVE_RE = re.compile(
    r",\s+(?:a|an)\s+(?:[a-z'-]+\s+){0,2}"
    r"(?:(?:reminder|testament|warning|sign|signal|symbol|proof|monument|echo|shadow|gesture|"
    r"detail|silence|pause|moment|truth|lesson|price|cost|fact|choice|move|act|shift|change|"
    r"measure|betrayal|confession|admission|verdict|indictment|commentary|reckoning|mirror|"
    r"reflection|omen|promise|threat|statement)\s+(?:that|which|of)\s+[^.!?]{4,95}"
    r"|[a-z]{3,}\s+that\s+(?:underscored|highlighted|emphasized|signaled|signalled|betrayed|"
    r"echoed|confirmed|cemented|reminded|suggested|proved|revealed|sealed|spoke\s+of|"
    r"testified\s+to|pointed\s+to|hinted\s+at|marked|captured|exposed|laid\s+bare|"
    r"foreshadowed|mirrored)\b[^.!?]{2,85})[.!?]$",
    re.IGNORECASE,
)
PARTICIPLE_ABSOLUTE_RE = re.compile(
    r",\s+(?:his|her|their|its)\s+(?:[a-z'-]+\s+){0,2}[a-z]{3,}\s+(?:a|an)\s+(?:[a-z'-]+\s+){0,2}"
    r"(?:verdict|indictment|commentary|judgment|judgement|testament|reminder|monument|warning|"
    r"rebuke|reproach|accusation|confession|admission|betrayal|mockery|mirror|reflection|measure|"
    r"proof|evidence|answer|reply|retort|challenge|threat|promise|sentence|epitaph|eulogy|sermon|"
    r"lesson|lecture|record|emblem|symbol|sign|signal|omen|parable|allegory|metaphor|echo|shadow|"
    r"ghost|weight|burden|price|cost)\b[^.!?]{0,70}[.!?]$",
    re.IGNORECASE,
)

# --- S08b: Structural dead idioms ---
DEAD_IDIOM_STRUCTURAL_RE = re.compile(
    r"\b(?:"
    r"waves?\s+of\s+(?:emotion|grief|relief|anger|dread|guilt|shame|panic|despair|nostalgia|regret|fury|sadness|sorrow|fear|pity|revulsion|disgust|gratitude|tenderness|longing|bitterness|exhaustion|weariness|nausea)"
    r"|(?:silence|quiet|stillness|pause|look|glance|gaze|eyes)\b[^.!?;]{0,30}\b(?:said|spoke|told|meant|carried|conveyed)\s+(?:far\s+|much\s+)?more\s+than\s+(?:any\s+)?words"
    r"|silence\s+(?:that\s+)?(?:spoke|said|answered)\s+(?:louder|clearer|more\s+clearly)\s+than\s+words"
    r"|(?:thick|heavy|charged|laden|pregnant)\s+with\s+(?:unspoken|unsaid|unvoiced)"
    r"|like\s+a\s+(?:thunderbolt|bolt\s+from\s+the\s+blue|physical\s+blow)"
    r"|(?:struck|hit)\s+(?:him|her|them|me|(?-i:[A-Z][a-z]+))\s+like\s+a\s+(?:blow|slap|punch|hammer|bolt|thunderbolt|lightning\s+bolt|wave|ton\s+of\s+bricks|cold\s+hand|physical\s+blow|cold\s+wave)"
    r")\b",
    re.IGNORECASE,
)

# --- S09: Triads (asyndetic, mixed-determiner, prepositional, colon/closing syndetic) ---
TRIAD_AND_RE = re.compile(
    r"\b[A-Za-z][A-Za-z'-]+(?:\s+[A-Za-z'-]+){0,2},\s+"
    r"[A-Za-z][A-Za-z'-]+(?:\s+[A-Za-z'-]+){0,2},\s+and\s+"
    r"[A-Za-z][A-Za-z'-]+(?:\s+[A-Za-z'-]+){0,2}\b"
)
_DET = r"(?:the|a|an|his|her|their|its|no|my|our|your)"
_NP_CORE = r"[a-z][a-z'-]*(?:\s+[a-z'-]+){0,2}"
TRIAD_ASYNDETIC_RE = re.compile(
    rf"\b{_DET}\s+{_NP_CORE},\s+{_DET}\s+{_NP_CORE},\s+{_DET}\s+{_NP_CORE}\b",
    re.IGNORECASE,
)
TRIAD_MIXED_DET_RE = re.compile(
    r"\b(?:"
    r"(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?:the|a|an|his|her|their|its|no)\s+(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,2})(?=\s*[.!?;])"
    r"|(?:the|a|an|his|her|their|its|no)\s+(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?:the|a|an|his|her|their|its|no)\s+(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,2})(?=\s*[.!?;])"
    r"|(?:the|a|an|his|her|their|its|no)\s+(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,1}),\s+"
    r"(?:the|a|an|his|her|their|its|no)\s+(?-i:[a-z][a-z'-]*(?:\s+[a-z'-]+){0,2})(?=\s*[.!?;])"
    r")",
    re.IGNORECASE,
)
TRIAD_PREP_RE = re.compile(
    r"\b(of|in|with|by|for|from|without|through|into|under|over|on|to|no|not|every|too)\s+"
    r"(?:[a-z'-]+\s+){0,3}[a-z'-]+,\s+"
    r"\1\s+(?:[a-z'-]+\s+){0,3}[a-z'-]+,\s+"
    r"(?:and\s+)?\1\s+(?:[a-z'-]+\s+){0,3}[a-z'-]+\b",
    re.IGNORECASE,
)
TRIAD_BARE_ASYNDETIC_RE = re.compile(
    r"(?:^|[\s:;])([A-Za-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?),\s+"
    r"([a-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?),\s+"
    r"([a-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?)(?=[.!?;:])"
)
TRIAD_COLON_SYNDETIC_RE = re.compile(
    r":\s+([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,3}),\s+"
    r"([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,3}),?\s+and\s+"
    r"([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,3})(?=[.!?;])"
)
TRIAD_SENT_SYNDETIC_RE = re.compile(
    r"(?:^|[:;\s])((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,2}),\s+"
    r"((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,2})(,?)\s+and\s+"
    r"((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z'-]+){0,2})(?=[.!?;])"
)
TRIAD_MID_SYNDETIC_RE = re.compile(
    r"(?:^|[:;\s])((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?),\s+"
    r"((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?),\s+and\s+"
    r"((?:(?:the|a|an|his|her|their|its|no|my|our|your)\s+)?[A-Za-z][a-z'-]{2,}(?:\s+[a-z'-]{2,})?)\b"
)
TRIAD_4PLUS_AFTER_RE = re.compile(
    r"^\s*,\s*(?:and|or|nor|the|a|an|his|her|their|its|no|my|our|your|every|this|that|these|those|[A-Z][a-z]+)\b"
)
TRIAD_CONNECTIVE_SKIP = {
    "however", "therefore", "though", "although", "indeed", "then", "now", "still", "yet",
    "perhaps", "meanwhile", "otherwise", "instead", "besides", "moreover", "furthermore",
    "thus", "hence", "also", "too", "yes", "no", "well", "first", "second", "third", "finally",
    "here", "there", "today", "tomorrow", "yesterday", "already", "always", "never", "often",
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
}
TRIAD_NON_ITEM_WORDS = TRIAD_CONNECTIVE_SKIP | {
    "of", "in", "on", "at", "to", "by", "for", "from", "with", "without", "as", "if", "when",
    "while", "that", "which", "who", "whom", "whose", "where", "and", "or", "but", "nor", "so",
    "he", "she", "they", "we", "it", "i", "you", "him", "them", "us", "me", "was", "were", "is",
    "are", "had", "has", "have", "did", "do", "does", "not", "very", "much", "more", "less",
    "than", "into", "onto", "upon", "about", "after", "before", "since", "until", "under", "over",
    "between", "through", "during", "because", "like", "such", "would", "could", "should", "might",
    "must", "can", "will", "shall", "may",
}

# --- S11: Forward flashes (case-sensitive names + conditional/habitual guard) ---
FORWARD_FLASH_RE = re.compile(
    r"\b(?:"
    r"(?:years|decades|months|weeks|days)\s+(?:later|from\s+(?:then|that\s+(?:day|night|morning|evening|hour|moment))|afterward|afterwards),?\s+(?:he|she|they|I|we|it|the|(?-i:[A-Z][a-z]+))\b[^.!?;]{0,30}\bwould\b"
    r"|in\s+the\s+(?:years|decades|months)\s+to\s+come,?\s+(?:he|she|they|I|we|it|the|(?-i:[A-Z][a-z]+))\b[^.!?;]{0,30}\bwould\b"
    r"|would\s+(?:later|come\s+to|never\s+again|one\s+day|someday|eventually|in\s+time|live\s+to|not\s+live\s+to)\s+[a-z]+\b"
    r"|would\s+(?:remember|understand|learn|regret|never\s+forget)\b"
    r"|would\s+never\s+(?:see|return|forgive|recover|set\s+foot|lay\s+eyes|be\s+the\s+same)\b"
    r"|would\s+(?:prove|turn\s+out)\s+to\s+be\b"
    r"|would\s+prove\s+(?:fatal|costly|decisive|ruinous|disastrous|prophetic|the\s+(?:undoing|end|ruin|making|death))\b"
    r"|would\s+(?:mark|become|remain|stand\s+as|go\s+down\s+as)\s+the\s+(?:beginning|end|start|close|turning\s+point|first|last|final)\b"
    r"|it\s+would\s+(?:be|take)\s+(?:(?:many|several|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|forty|fifty|\d+)\s+)?(?:years|decades|months|weeks|a\s+decade|a\s+year|half\s+a\s+century|a\s+generation)\s+before\b"
    r"|not\s+(?:for|until)\s+(?:another\s+)?(?:(?:many|several|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|\d+)\s+)?(?:years|decades|months|weeks|a\s+year|a\s+decade)\s+would\b"
    r"|only\s+(?:years|decades|months)\s+later\s+would\b"
    r"|(?:was|were)\s+(?:never|not)\s+(?:again\s+)?to\s+(?:see|return|forget|speak|meet|hear|find|set\s+foot|lay\s+eyes|cross|walk|ride|sail|live|wake)\b"
    r"|for\s+the\s+rest\s+of\s+(?:his|her|their|my)\s+life\b"
    r"|(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+could\s+not\s+(?:yet\s+)?know\b"
    r"|little\s+did\s+(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+know\b"
    r"|in\s+time,?\s+(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+would\b"
    r"|the\s+(?:last|final)\s+time\s+(?:he|she|they|I|we|(?-i:[A-Z][a-z]+))\s+would\b"
    r"|(?:did|could)\s+not\s+yet\s+(?:know|realize|understand|see|suspect|grasp|guess|recognize|foresee|imagine)\b"
    r"|(?:he|she|they|I|(?-i:[A-Z][a-z]+))\s+(?:did|could)\s+not\s+(?:then\s+)?(?:know|realize|suspect|guess|see|understand|imagine)\s+(?:then\s+)?(?:that|what|how|when)\b[^.!?;]{0,65}\bwould\b"
    r"|(?:no\s+one|nobody|neither(?:\s+(?:man|woman|of\s+them))?|none(?:\s+of\s+them)?)[^.!?;]{0,45}\b(?:knew|suspected|guessed|dreamed|imagined|realized|foresaw)\s+(?:then\s+)?(?:that|what|how|when)\b[^.!?;]{0,65}\bwould\b"
    r")",
    re.IGNORECASE,
)
FORWARD_FLASH_BARE_WOULD_RE = re.compile(
    r"^(?:would\s+(?:remember|understand|learn|regret|never\s+forget|never\s+(?:see|return|forgive|recover|set\s+foot|lay\s+eyes|be\s+the\s+same)|prove|turn\s+out|mark|become|remain|stand\s+as|go\s+down\s+as)|it\s+would\s+(?:be|take))\b",
    re.IGNORECASE,
)
FORWARD_FLASH_CONDITIONAL_GUARD_RE = re.compile(
    r"\b(?:if|whether|unless|though|although|lest|hope[ds]?|hoping|wish(?:ed|es)?|"
    r"expect(?:ed|s)?|trust(?:ed|s)?|pray(?:ed|s)?|promis(?:ed|es)?|swore|swear|said|told|"
    r"thought|believed|supposed|imagined|reckoned|wondered|sure|certain|doubt(?:ed|s)?|"
    r"afraid|feared|asked|who\s+was|who\s+were)\b",
    re.IGNORECASE,
)

# --- S14: Adverbial & manner speech tags (dialogue-quote-adjacent narration only) ---
_SPEECH_VERBS = (
    r"(?:said|asked|replied|answered|whispered|muttered|snapped|added|spoke|murmured|"
    r"called(?:\s+(?:back|out))?|shouted|told|rejoined|returned|remarked|observed|"
    r"demanded|insisted|warned|urged|exclaimed|cried(?:\s+out)?|growled|hissed|barked|"
    r"breathed|grumbled|groaned|drawled|sneered|scoffed|stammered|stuttered|protested|"
    r"pleaded|begged|yelled|roared|declared|admitted|confessed|continued|interrupted)"
)
_TAG_SUBJ_OBJ = (
    r"(?:he|she|they|I|him|her|them|me|us|you|"
    r"the\s+(?:man|woman|boy|girl|clerk|captain|governor|general|priest|doctor|old\s+man|alcalde)|"
    r"(?-i:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?))"
)
ADVERBIAL_SPEECH_TAG_RE = re.compile(
    rf"\b{_SPEECH_VERBS}(?:\s+{_TAG_SUBJ_OBJ})?(?:,\s*|\s+)"
    rf"(?:(?:almost|very|too|more|quite)\s+)?([A-Za-z]{{4,}}ly)\b",
    re.IGNORECASE,
)
PRE_ADVERB_SPEECH_TAG_RE = re.compile(
    rf"\b{_TAG_SUBJ_OBJ}\s+([A-Za-z]{{4,}}ly)\s+{_SPEECH_VERBS}\b",
    re.IGNORECASE,
)
MANNER_SPEECH_TAG_RE = re.compile(
    rf"\b{_SPEECH_VERBS}(?:\s+{_TAG_SUBJ_OBJ})?(?:,\s*|\s+)with\s+"
    rf"(?:a\s+|an\s+)?(?:([a-z'-]+)\s+)?([a-z]+)\b",
    re.IGNORECASE,
)
SAFE_LY_WORDS = {
    "only", "really", "finally", "already", "early", "nearly", "barely", "simply", "hardly",
    "merely", "mostly", "partly", "chiefly", "mainly", "usually", "commonly", "generally",
    "especially", "particularly", "actually", "certainly", "surely", "probably", "possibly",
    "apparently", "evidently", "obviously", "directly", "immediately", "presently", "instantly",
    "shortly", "lately", "recently", "previously", "formerly", "originally", "eventually",
    "gradually", "constantly", "frequently", "occasionally",
    "homely", "family", "assembly", "likely", "unlikely", "friendly", "unfriendly", "costly",
    "lovely", "lonely", "lively", "elderly", "orderly", "disorderly", "daily", "weekly",
    "monthly", "yearly", "hourly", "nightly", "manly", "womanly", "motherly", "fatherly",
    "brotherly", "sisterly", "kingly", "princely", "lordly", "courtly", "priestly", "saintly",
    "soldierly", "scholarly", "neighborly", "neighbourly", "ghastly", "grisly", "sickly",
    "silly", "chilly", "hilly", "oily", "curly", "surly", "burly", "holy", "jolly", "belly",
    "folly", "gully", "jelly", "rally", "tally", "valley", "alley", "volley", "trolley",
    "pulley", "bully", "apply", "reply", "supply", "comply", "imply", "rely",
}
SPEECH_MANNER_NOUNS = EMOTION_STATE_NOUNS | {
    "urgency", "finality", "authority", "conviction", "emphasis", "gravity", "severity",
    "formality", "politeness", "civility", "coldness", "dryness", "flatness", "sharpness",
    "softness", "hardness", "restraint", "precision", "care", "irony", "sarcasm", "mockery",
    "venom", "heat", "vehemence", "intensity", "emotion", "feeling", "meaning", "intent",
    "purpose", "boredom", "weariness", "exhaustion", "irritation", "exasperation", "impatience",
    "reluctance", "hesitation", "resignation", "defiance", "amusement", "annoyance", "scorn",
    "disdain", "contempt", "bitterness", "dread", "anger", "fury", "wrath", "grief", "sorrow",
}

# --- S15: Tourist foreign filler inside English dialogue ---
TOURIST_FOREIGN_RE = re.compile(
    r"(?:"
    r"\bs[ií],?\s*(?:se[nñ]or(?:a|ita)?|amigo|patr[oó]n|capit[aá]n|coronel|general|padre|doctor)\b"
    r"|\bmuchas\s+gracias\b"
    r"|\bgracias,\s*(?:se[nñ]or(?:a|ita)?|amigo|patr[oó]n|dios)\b"
    r"|\bgracias(?=[!,.])"
    r"|\bpor\s+favor(?:,\s*(?:se[nñ]or(?:a|ita)?|amigo))?\b"
    r"|\bbuenos\s+d[ií]as\b|\bbuenas\s+(?:tardes|noches)\b"
    r"|\bpor\s+dios\b|\bdios\s+m[ií]o\b|\bmadre\s+de\s+dios\b|\bv[aá]lgame\s+dios\b"
    r"|\bay,?\s+(?:dios|caramba|madre|se[nñ]or(?:a|ita)?|amigo|hombre|mi)\b"
    r"|\bcaramba\b"
    r"|(?:^\s*|\b)bueno(?=,|!|\.)"
    r"|(?:,\s*|\bmi\s+)hombre\b|\bhombre(?=[!,.])"
    r"|(?:,\s*|\bmi\s+)amigo\b|\badi[oó]s(?:,?\s*(?:se[nñ]or(?:a|ita)?|amigo|patr[oó]n))?\b"
    r"|\bvaya\b|\boiga\b|\bqu[eé]\s+pasa\b|\bhasta\s+(?:luego|ma[nñ]ana|la\s+vista)\b|\bqui[eé]n\s+sabe\b|\bmuy\s+bien\b"
    r"|\bmerci(?:\s+(?:beaucoup|bien|monsieur|madame|mademoiselle|mon\s+ami))?\b"
    r"|\bs'il\s+vous\s+pla[iî]t\b"
    r"|\b(?:monsieur|madame|mademoiselle)\b(?!\s+(?-i:[A-Z][a-z]+))"
    r"|\boui,\s*(?:monsieur|madame|mademoiselle|mon\s+ami|bien\s+s[uû]r)\b"
    r"|\bmon\s+dieu\b|\bsacr[eé]?\s+bleu\b|\bc'est\s+la\s+vie\b|\bvoil[aà]\b|\bmon\s+ami\b|\bmon\s+cher\b|\bma\s+ch[eè]re\b|\bbonjour\b|\bbonsoir\b|\bau\s+revoir\b|\bn'est-ce\s+pas\b|\bparbleu\b"
    r")",
    re.IGNORECASE,
)

# --- S16: Summary transition openers (generalized temporal-span + passing-verb patterns) ---
_QUANT_NUM = r"(?:a|an|one|another|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|few|a\s+few|several|many|some|half\s+a\s+dozen|a\s+dozen|\d+)"
_MOD_ADJ = r"(?:(?:long|short|quiet|slow|dry|wet|cold|hot|bitter|hard|lean|bleak|empty|uneventful|dusty|rainy|restless|uneasy|still|calm|whole|full|passing|ensuing|intervening|subsequent)\s+){0,2}"
_TIME_UNIT_PL = r"(?:hours|days|weeks|fortnights|months|years|decades|seasons|winters|summers|springs|autumns)"
_TIME_SPAN = rf"(?:{_TIME_UNIT_PL}|spring|summer|autumn|fall|winter|season|rains|drought|dry\s+season|rainy\s+season)"
_LONG_UNIT_SG = r"(?:week|fortnight|month|year|decade|season|spring|summer|autumn|fall|winter|dry\s+season|rainy\s+season)"
_PASSING_VERB = (
    r"(?:passed|wore\s+on|went\s+by|dragged\s+on|dragged\s+by|dragged|slipped\s+by|"
    r"slipped\s+past|slipped\s+away|crept\s+by|crept\s+past|rolled\s+on|rolled\s+by|"
    r"stretched\s+on|stretched\s+out|drifted\s+by|drifted\s+past|crawled\s+by|"
    r"flew\s+by|elapsed|came\s+and\s+went|turned|faded|deepened|gave\s+way|melted\s+away)"
)
_MONTH_NAME = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
SUMMARY_TRANSITION_RE = re.compile(
    rf"^(?:"
    rf"(?:Over|During|Through|Throughout|For)\s+the\s+(?:next|following|ensuing|coming|past|succeeding|intervening)\s+(?:{_QUANT_NUM}\s+)?{_MOD_ADJ}(?:{_TIME_SPAN}|{_LONG_UNIT_SG})"
    rf"|In\s+the\s+(?:next|following|ensuing|coming|succeeding|intervening)\s+(?:{_QUANT_NUM}\s+)?{_MOD_ADJ}{_TIME_SPAN}"
    rf"|(?:(?:In|During|Through|Over|For)\s+)?The\s+{_MOD_ADJ}(?:{_TIME_SPAN}|{_LONG_UNIT_SG})\s+that\s+followed"
    rf"|As\s+the\s+{_MOD_ADJ}(?:{_TIME_SPAN}|{_LONG_UNIT_SG})\s+{_PASSING_VERB}"
    rf"|(?:The\s+)?(?:next|following|ensuing|intervening)\s+(?:{_QUANT_NUM}\s+)?{_MOD_ADJ}{_TIME_SPAN}\s+(?:passed|brought|saw|wore\s+on|went\s+by|slipped\s+by|slipped\s+past|dragged|drifted\s+by|proved|were|elapsed)"
    rf"|(?:The\s+)?(?:Hours|Days|Weeks|Months|Seasons|Years)\s+(?:turned\s+into|became|stretched\s+into|ran\s+into|bled\s+into|faded\s+into|gave\s+way\s+to|slipped\s+into|rolled\s+into|merged\s+into)\s+(?:days|weeks|months|seasons|years|decades)"
    rf"|(?:The\s+)?(?:days|weeks|months|years|fortnights|spring|summer|autumn|fall|winter|season)\s+{_PASSING_VERB}"
    rf"|(?:{_QUANT_NUM}\s+)?{_MOD_ADJ}(?:days|weeks|fortnights|months|years|decades|seasons|{_LONG_UNIT_SG})\s+(?:passed|went\s+by|wore\s+on|dragged\s+on|dragged\s+by|dragged|slipped\s+by|slipped\s+past|slipped\s+away|crept\s+by|crept\s+past|drifted\s+by|drifted\s+past|rolled\s+on|rolled\s+by|stretched\s+on|stretched\s+out|crawled\s+by|flew\s+by|elapsed|came\s+and\s+went)"
    rf"|(?:(?:{_QUANT_NUM}\s+{_MOD_ADJ})?(?:days|weeks|fortnights|months|years|decades|seasons)|(?:a|one|another)\s+{_MOD_ADJ}{_LONG_UNIT_SG})\s+(?:later|afterward|afterwards)(?:\s*,|\s+(?:the|a|an|he|she|they|it|there|no|not|word|news|(?-i:[A-Z][a-z]+))\b)"
    rf"|For\s+(?:{_QUANT_NUM}\s+{_MOD_ADJ}(?:weeks|fortnights|months|years|seasons|{_LONG_UNIT_SG})|{_MOD_ADJ}(?:weeks|fortnights|months|years|seasons))(?:\s+(?:after|afterward|afterwards|following\s+that|thereafter|on\s+end|running|straight))?(?:\s*,|\s+(?:the|a|an|he|she|they|it|there|no|not|nobody|nothing|little|(?-i:[A-Z][a-z]+))\b)"
    rf"|For\s+(?:{_QUANT_NUM}\s+{_MOD_ADJ}days|{_MOD_ADJ}days)(?:\s+(?:after|afterward|afterwards|on\s+end|running|straight))?\s*,"
    rf"|(?:For|During|Through|Throughout|Over)\s+(?:the\s+(?:rest|remainder|balance|greater\s+part|better\s+part|course|whole|bulk|length)\s+of|much\s+of|most\s+of|all\s+of)\s+(?:the\s+|that\s+|this\s+)?(?:(?:next|following|ensuing)\s+)?(?:{_QUANT_NUM}\s+)?{_MOD_ADJ}(?:{_TIME_SPAN}|{_LONG_UNIT_SG}|{_MONTH_NAME})"
    rf"|(?:In|Over|During)\s+the\s+{_MOD_ADJ}{_TIME_SPAN}\s+(?:since|ahead|to\s+follow|afterward|afterwards|following)\b"
    rf"|Throughout\s+(?:the|that|this)\s+{_MOD_ADJ}(?:{_LONG_UNIT_SG}|drought|rains|weeks|months|years|{_MONTH_NAME})"
    rf"|After\s+(?:{_QUANT_NUM}\s+{_MOD_ADJ}(?:days|weeks|fortnights|months|years|seasons|{_LONG_UNIT_SG})|{_MOD_ADJ}(?:days|weeks|fortnights|months|years|seasons))(?:\s+of\b|\s*,)"
    rf"|Between\s+(?:{_MONTH_NAME}|spring|summer|autumn|fall|winter)\s+and\s+(?:{_MONTH_NAME}|spring|summer|autumn|fall|winter)\s*,"
    rf"|By\s+the\s+(?:end|close|middle|turn)\s+of\s+(?:the\s+|that\s+)?{_MOD_ADJ}{_LONG_UNIT_SG}"
    rf"|By\s+the\s+time\s+(?:the\s+)?(?:spring|summer|autumn|fall|winter|rains|drought|dry\s+season|rainy\s+season|next\s+{_LONG_UNIT_SG}|{_MONTH_NAME})\s+(?:arrived|came|returned|ended|closed|broke|lifted|passed|settled|began|set\s+in|rolled\s+around|drew\s+to\s+a\s+close)"
    rf"|(?:Little|Nothing|Not\s+much|Much)\s+(?:changed|happened|altered|stirred|moved|occurred|transpired)\s+(?:over|during|in|for|through|throughout)\s+(?:the|that|those)\s+"
    rf")",
    re.IGNORECASE,
)

# --- S17: Polysyndeton runs (tight unpunctuated OR comma-separated coordinate chains) ---
POLYSYNDETON_SUBORD_RE = re.compile(
    r"\b(?:when|while|where|who|whom|whose|which|that|if|because|since|though|although|"
    r"until|unless|before|after|but|or|nor|yet|than|whether)\b",
    re.IGNORECASE,
)
POLYSYNDETON_TIGHT_RE = re.compile(
    r"(?:,\s*|\b)and\s+([A-Za-z0-9'-]+(?:\s+[A-Za-z0-9'-]+){0,7})(?:,\s*|\s+)and\s+"
    r"([A-Za-z0-9'-]+(?:\s+[A-Za-z0-9'-]+){0,7})(?:,\s*|\s+)and\s+"
    r"([A-Za-z0-9'-]+(?:\s+[A-Za-z0-9'-]+){0,6})",
    re.IGNORECASE,
)
POLYSYNDETON_COMMA_CHAIN_RE = re.compile(
    r",\s+and\b(?:\s+[A-Za-z0-9'-]+){1,14},\s+and\b(?:\s+[A-Za-z0-9'-]+){1,14},\s+and\b",
    re.IGNORECASE,
)

# --- S18: Chronicler structural essay tells ---
CHRONICLER_FRAMING_RE = re.compile(
    r"\b(?:to\s+(?:understand|appreciate)\b[^.!?;]{1,60},\s*(?:one|we|you)\s+must\s+(?:first\s+)?"
    r"(?:look|turn|examine|consider|begin|start|trace|remember|grasp|recognize|see|go\s+back|return)"
    r"|before\s+one\s+can\s+understand\b[^.!?;]{1,60},\s*one\s+must\b)",
    re.IGNORECASE,
)

# --- S04 helpers: micro-gesture extended patterns & literal labor/weather exclusion ---
SET_DOWN_CARE_RE = re.compile(
    r"\b(?:set|sets|put|puts|laid|lays|placed)\s+(?:the\s+|his\s+|her\s+|a\s+)?[a-z]+\s+down\s+with\s+(?:[a-z]+\s+)?care\b",
    re.IGNORECASE,
)
MICRO_GESTURE_EXTENDED_RE = re.compile(
    r"\b(?:"
    r"(?:jaw|jaws|jawline|mouth|lips|chin|face)\s+set\s+(?:hard|tight|in\s+a\s+(?:thin|hard|tight|flat|grim)\s+line)"
    r"|(?:knuckles|fingers|hands?|face|cheeks?|lips|jaw|eyes|gaze|shoulders?|spine|throat)\s+(?:went|had\s+gone|turned)\s+(?:white|pale|rigid|stiff|tense|slack|still|cold|hard|flat)"
    r"|(?:drummed|tapped)\s+(?:his|her|their)\s+(?:fingers|knuckles|nails)\b[^.!?]{0,55}\b(?:went|fell|grew|stopped)\s+still"
    r"|(?:twitch(?:ed|ing)?|tick(?:ed|ing)?|tighten(?:ed|ing)?|work(?:ed|ing)?|jump(?:ed|ing)?|flex(?:ed|ing)?|puls(?:ed|ing)?|throb(?:bed|bing)?|harden(?:ed|ing)?|narrow(?:ed|ing)?|pinch(?:ed|ing)?|whiten(?:ed|ing)?|clench(?:ed|ing)?|set\s+hard)\b[^.!?;]{0,45}\b(?:corner|corners|hinge|line|base|side|sides|edge|bridge|hollow|muscle|vein)\s+of\s+(?:his|her|their|(?-i:[A-Z][a-z]+)'s)\s+(?:jaw|jawline|mouth|lips?|eyes?|throat|cheek|cheeks|temple|temples|nose|brow|neck)"
    r"|a\s+(?:muscle|vein|nerve|tic)\s+(?:in|at|along|under)\s+(?:his|her|their|(?-i:[A-Z][a-z]+)'s)\s+(?:jaw|jawline|cheek|temple|neck|throat|forehead)\s+(?:twitched|ticked|jumped|flexed|worked|pulsed|throbbed|tightened|clenched)"
    r")\b",
    re.IGNORECASE,
)
HAND_GRIP_PART_RE = re.compile(
    r"\b(?:hand|hands|finger|fingers|fist|fists|knuckle|knuckles|grip|shoulder|shoulders)\b",
    re.IGNORECASE,
)
LITERAL_LABOR_CONTEXT_RE = re.compile(
    r"\b(?:oar|oars|rope|ropes|line|lines|rein|reins|wheel|helm|tiller|hilt|axe|ax|pick|pickaxe|"
    r"shovel|spade|rifle|gun|musket|pistol|knife|blade|hammer|saw|chisel|wrench|crowbar|bar|"
    r"beam|lever|knot|lasso|reata|riata|halter|bridle|saddle|saddlehorn|pommel|strap|harness|"
    r"chain|anchor|halyard|sheet|brace|rigging|cargo|crate|sack|bale|bucket|pail|handle|haft|"
    r"shaft|pole|staff|rung|ladder|ledge|rock|stone|branch|limb|cold|frost|ice|freezing|frozen|"
    r"chill|wind|snow|numb|numbed|numbing|lashed|bound|tied|shackled|ironed|irons|fettered|"
    r"cuffed|manacled|pulling|hauling|heaving|hoisting|rowing|digging|chopping|lifting)\b",
    re.IGNORECASE,
)

# --- S13 & S03: Timeless-present review queue + comprehensive English past-verb set ---
TIMELESS_PRESENT_RE = re.compile(
    r"\b(?:is|are|stops|turns|becomes|makes|leaves|kills|costs|buys|holds|breaks|takes|gives|"
    r"keeps|wins|loses|belongs|means|remains|requires|demands|lasts|grows|falls|speaks|tells|knows|"
    r"happens|endures|outlasts|feeds|rules|governs)\b"
)
PAST_VERB_HINT_RE = re.compile(
    r"\b(?:was|were|had|did|said|told|went|came|stood|sat|walked|rode|took|gave|made|knew|saw|heard|"
    r"felt|kept|left|brought|held|looked|asked|answered|signed|wrote|read|found|turned|stopped|"
    r"arose|ate|awoke|beat|became|began|beheld|bent|bet|bade|bid|bound|bit|bled|blew|bore|bought|"
    r"bred|broke|built|burnt|burst|cast|caught|chose|clung|cost|crept|cut|dealt|died|dug|drank|"
    r"dreamt|drew|drove|dwelt|eyed|fed|fell|fled|flew|flung|forbade|forgot|forgave|forsook|fought|"
    r"froze|got|grew|hung|hid|hit|hurt|knelt|laid|lain|lay|leapt|learnt|led|lent|let|lied|lit|"
    r"lost|meant|met|mistook|overcame|overtook|owed|paid|put|quit|ran|rang|rid|rose|sang|sank|"
    r"sent|set|shook|shed|shone|shod|shot|shrank|shut|slain|slept|slew|slid|slit|slung|slunk|"
    r"smelt|smote|sold|sought|spat|sped|spelt|spent|spilt|spit|split|spoilt|spoke|sprang|spread|"
    r"spun|stank|stole|struck|strode|strove|strung|stuck|stung|stunk|sung|sunk|swam|swept|swore|"
    r"swung|taught|thought|threw|tied|tore|trod|understood|undertook|upheld|used|wed|wept|"
    r"withdrew|withheld|withstood|woke|won|wore|wound|wove|wrung|"
    r"thrust|leant|overheard|upset|befell|undid|repaid|retold|rewrote|underwent|partook|forbore|"
    r"could|would|should|might|wasn't|weren't|hadn't|didn't|couldn't|wouldn't|shouldn't)\b",
    re.IGNORECASE,
)
FINITE_AUX_RE = re.compile(
    r"\b(?:am|has|have|do|does|can|will|shall|may|must|don't|doesn't|isn't|aren't|can't|won't|"
    r"he's|she's|it's|that's|there's|here's|what's|who's|let's|"
    r"[a-z]+'(?:d|ll|ve|re|m))\b",
    re.IGNORECASE,
)
NON_DET_ED_VERB_RE = re.compile(
    r"(?<!\ba\s)(?<!\ban\s)(?<!\bthe\s)(?<!\bno\s)(?<!\bhis\s)(?<!\bher\s)(?<!\btheir\s)(?<!\bits\s)\b[a-z]{3,}ed\b"
)
LOG_OR_HEADING_RE = re.compile(
    r"(?:°|\b(?:Lat|Long)\.\s*\d|^[IVXLCDM]+\.?$|"
    r"^(?:[A-Z]\.\s*){1,4}$|"
    r"^(?:Chapter|Part|Section|Book|Act|Scene|Appendix|Entry|Log)\b|"
    r"^(?:No|Vol|Fig|Ch|Sec|Art|p|pp)\.\s*\d|"
    r",\s+(?:1[6-9]\d\d|20\d\d)\b|"
    r"^\d+(?::\d+)?\s*(?:a\.?m\.?|p\.?m\.?|o'clock|bells?)\.?$|"
    r"^(?:(?:half\s+past|quarter\s+(?:past|to))\s+)?(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)\s+(?:o'clock|bells?)\.?$|"
    r"^half\s+past\s+(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\.?$|"
    r"^(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|"
    r"January|February|March|April|May|June|July|August|September|October|November|December|"
    r"Jan\.|Feb\.|Mar\.|Apr\.|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)\b[^.!?]{0,25}\d)",
    re.IGNORECASE,
)
_STRICT_DETERMINERS = {
    "a", "an", "the", "no", "his", "her", "their", "its", "my", "our", "your", "every", "another",
}
_NON_VERB_ED_WORDS = {
    "hundred", "hatred", "kindred", "sacred", "naked", "wicked", "wretched", "rugged", "ragged",
    "crooked", "jagged", "beloved", "dogged", "red", "bed", "sled", "shred", "seed", "weed",
    "reed", "deed", "speed", "creed", "greed", "steed", "tweed", "watershed", "bloodshed",
    "woodshed", "cowshed", "seedbed", "riverbed", "flowerbed", "hotbed", "deathbed", "sickbed",
    "childbed", "newlywed", "unwed",
}
_NON_NOUN_AFTER_VERB = {
    "the", "a", "an", "his", "her", "their", "its", "my", "our", "your", "this", "that", "these",
    "those", "him", "them", "me", "us", "it", "you", "in", "on", "at", "to", "by", "for",
    "from", "with", "without", "of", "up", "down", "out", "off", "away", "back", "over", "under",
    "into", "onto", "through", "about", "around", "across", "along", "after", "before", "until",
    "since", "as", "than", "when", "where", "while", "and", "or", "but", "so", "too", "here",
    "there", "now", "then", "again", "once", "twice", "already", "still", "yet", "fast", "hard",
    "long", "well", "quietly", "slowly", "softly", "not", "never", "inside", "outside", "aside",
}
_ATTR_MOD_BEFORE_ED = {
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "some", "any",
    "few", "several", "many", "old", "new", "cold", "dry", "wet", "dark", "pale", "grey", "gray",
    "black", "white", "red", "brown", "long", "short", "tall", "small", "large", "heavy", "thin",
    "thick", "empty", "bare", "flat", "hard", "soft", "sharp", "raw", "fresh", "deep", "high",
    "low", "wild", "quiet", "still", "dead", "half", "barely", "freshly", "newly", "well", "ill",
    "only", "just",
}
_PARTICIPLE_LEAD_ADVS = {
    "not", "never", "still", "already", "just", "only", "barely", "hardly", "nearly", "almost",
    "half", "long", "now", "then", "always", "once", "even", "too", "so", "quite", "rather",
    "all", "well", "ill", "badly", "poorly", "freshly", "newly", "deeply", "cleanly", "tightly",
    "wide", "fast", "yet", "ever", "more", "most", "less", "least", "utterly", "completely",
    "wholly", "entirely", "partly", "scarcely", "simply",
}
_PAST_PARTICIPLE_IRREG = {
    "left", "lost", "paid", "built", "shut", "cut", "found", "sold", "bound", "spent", "held",
    "kept", "sent", "set", "hung", "struck", "caught", "taught", "bought", "brought", "fought",
    "thought", "sought", "wound", "ground", "bent", "lent", "meant", "dealt", "felt", "heard",
    "made", "read", "said", "told", "led", "fed", "bred", "shed", "spread", "split", "cast",
    "put", "hurt", "hit", "lit", "rid", "wed", "burnt", "learnt", "spelt", "spilt", "spoilt",
    "smelt", "dreamt", "leapt", "knelt", "dwelt", "broken", "written", "spoken", "forgotten",
    "hidden", "taken", "given", "driven", "frozen", "chosen", "beaten", "torn", "worn", "sworn",
    "blown", "thrown", "known", "shown", "grown", "seen", "done", "gone", "drawn", "borne",
    "born", "fallen", "risen", "shaken", "stolen", "woven", "swollen", "proven", "sunken",
    "shrunken", "clad", "shod", "slain", "lain",
}
_NO_SUBJ_PASSIVE_FRAG_RE = re.compile(
    r"^(?:"
    r"(?:nothing|none|little|not\s+much)\s+(?:left|said|spoken|done|heard|seen|found|paid|signed|written|gained|owed|spared|saved|wasted)\b"
    r"|(?:no|not\s+a|not\s+one)\s+(?!one\b|body\b|man\b|woman\b|person\b|soldier\b|rider\b|guard\b|clerk\b)(?:[a-z'-]+\s+){1,2}(?:left|spoken|said|done|heard|seen|found|paid|signed|written|gained|owed|spared|saved|wasted)\b"
    r"|(?:only|just|barely|hardly|scarcely)\s+(?!he\b|she\b|they\b|we\b|i\b|the\s+(?:men|boys|soldiers|guards|riders|officers|clerks)\b|(?-i:[A-Z][a-z]+)\b)(?:[a-z'-]+\s+){1,3}left(?=\s*(?:[.!?]|to\b|of\b|in\b|on\b|for\b|but\b|by\b))"
    r"|(?:a|an|one|two|three|four|five|six|seven|eight|nine|ten|few|several|half\s+an?)\s+(?:hour|hours|day|days|week|weeks|month|months|year|years|mile|miles|league|leagues|yard|yards|minute|minutes|drop|crust|coin|bullet|cartridge|shot|ration|rations|candle|candles|match|matches)\s+left\b"
    r")",
    re.IGNORECASE,
)
_PRONOUN_PRESENT_FINITE_RE = re.compile(
    r"\b(?:(?:i|we|you|they)\s+(?:know|think|see|hear|feel|seem|look|come|go|take|make|get|give|find|tell|say|want|need|keep|hold|stand|sit|live|work|sail|ride|wait|believe|suppose|remember|understand|mean|hope|fear|doubt|wish|agree|refuse)"
    r"|(?:he|she|it|this|that|nobody|no\s+one|everyone|someone|nothing)\s+[a-z]{3,}s)\b",
    re.IGNORECASE,
)
_NARRATIVE_IMPERATIVE_RE = re.compile(
    r"^(?:see|consider|take|note|remember|suppose|imagine|mark|observe|compare|recall|let|go|come|look|listen|wait|stay|stop|hold|keep|leave|turn|watch|think)\b(?!\s+of\b)",
    re.IGNORECASE,
)
_RHETORICAL_Q_RE = re.compile(
    r"^(?:who|what|where|when|why|how|which|whose|and|or|but)\b",
    re.IGNORECASE,
)

# Irregular verb & family expansions for subtext leak checking
IRREGULAR_FAMILIES: dict[str, set[str]] = {
    "lose": {"lose", "loses", "losing", "lost", "loss", "losses"},
    "losing": {"lose", "loses", "losing", "lost", "loss", "losses"},
    "lost": {"lose", "loses", "losing", "lost", "loss", "losses"},
    "fear": {"fear", "fears", "feared", "fearing", "fearful", "afraid", "dread", "dreaded"},
    "fears": {"fear", "fears", "feared", "fearing", "fearful", "afraid", "dread", "dreaded"},
    "afraid": {"fear", "fears", "feared", "fearing", "fearful", "afraid", "dread", "dreaded"},
    "hide": {"hide", "hides", "hiding", "hid", "hidden", "secret", "secrets"},
    "keep": {"keep", "keeps", "keeping", "kept"},
    "leave": {"leave", "leaves", "leaving", "left"},
    "break": {"break", "breaks", "breaking", "broke", "broken"},
    "betray": {"betray", "betrays", "betrayed", "betraying", "betrayal"},
    "trust": {"trust", "trusts", "trusted", "trusting", "distrust", "mistrust"},
    "guilt": {"guilt", "guilty", "shame", "ashamed", "remorse"},
    "grief": {"grief", "grieve", "grieves", "grieved", "grieving", "mourn", "mourning"},
    "pride": {"pride", "proud", "humiliate", "humiliated", "humiliation"},
    "anger": {"anger", "angry", "furious", "rage", "wrath"},
    "love": {"love", "loves", "loved", "loving", "beloved"},
    "power": {"power", "powerful", "powerless"},
    "debt": {"debt", "debts", "owe", "owes", "owed", "owing"},
    "owe": {"debt", "debts", "owe", "owes", "owed", "owing"},
}

STOPWORDS = {
    "a", "about", "after", "again", "against", "all", "also", "am", "an", "and", "any", "are", "as",
    "at", "back", "be", "because", "been", "before", "behind", "being", "between", "both", "but", "by",
    "came", "can", "could", "day", "did", "do", "does", "down", "during", "each", "elias", "even",
    "every", "few", "first", "for", "from", "get", "go", "got", "had", "has", "have", "he", "her",
    "here", "him", "his", "how", "i", "if", "in", "into", "is", "it", "its", "just", "like", "made",
    "make", "man", "many", "may", "men", "more", "most", "much", "must", "my", "never", "new", "no",
    "not", "now", "of", "off", "old", "on", "once", "one", "only", "or", "other", "our", "out", "over",
    "own", "said", "same", "saw", "say", "see", "she", "should", "since", "so", "some", "still", "such",
    "than", "that", "the", "their", "them", "then", "there", "these", "they", "thing", "things", "this",
    "those", "three", "through", "time", "to", "too", "two", "under", "until", "up", "upon", "us",
    "very", "was", "way", "we", "well", "went", "were", "what", "when", "where", "which", "while",
    "who", "whom", "whose", "why", "will", "with", "without", "would", "year", "years", "yet", "you",
    "your", "caleb", "castro", "alvarado", "vallejo", "pico", "sutter", "jessie", "carson", "victoria",
    "julian", "silas",
}


def load_rules(path: Path = RULES_PATH) -> dict[str, Any]:
    with path.open("rb") as f:
        return tomllib.load(f)


def normalize_quotes(text: str) -> str:
    return (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
    )


def strip_quoted_dialogue(text: str) -> tuple[str, list[tuple[int, str]]]:
    """
    Replace quoted speech with spaces of identical length so character offsets stay exact.
    Returns (narration_only_text, list of (start_offset, dialogue_text)).
    """
    norm = normalize_quotes(text)
    out = list(norm)
    dialogues: list[tuple[int, str]] = []
    in_quote = False
    q_start = 0

    for i, ch in enumerate(norm):
        if ch == '"':
            if not in_quote:
                in_quote = True
                q_start = i
            else:
                dialogues.append((q_start + 1, norm[q_start + 1 : i]))
                for j in range(q_start, i + 1):
                    out[j] = " "
                in_quote = False
    if in_quote:
        dialogues.append((q_start + 1, norm[q_start + 1 :]))
        for j in range(q_start, len(norm)):
            out[j] = " "
    return "".join(out), dialogues


def offset_to_line(line_starts: list[tuple[int, int]], offset: int) -> int:
    result = line_starts[0][0]
    for line_no, start_off in line_starts:
        if start_off <= offset:
            result = line_no
        else:
            break
    return result


def split_sentences_with_offsets(text: str) -> list[tuple[int, int, str]]:
    def _mask_dots(m: re.Match[str]) -> str:
        return m.group(0).replace(".", "_")

    protected = re.sub(
        r"\b(?:P\.M|A\.M|p\.m|a\.m|U\.S\.S|H\.M\.S|U\.S|N\.E|N\.W|S\.E|S\.W|B\.C|A\.D|e\.g|i\.e|Ph\.D)\.",
        _mask_dots,
        text,
    )
    protected = re.sub(r"\b[A-Z]\.(?=\s+[A-Z]\.)", _mask_dots, protected)
    protected = re.sub(r"(?<=\d)\s*(?:ft|in|deg|sq|lbs|lb|oz)\.", _mask_dots, protected, flags=re.IGNORECASE)
    protected = re.sub(r"\bno\.(?=\s*\d)", _mask_dots, protected)
    protected = re.sub(
        r"\b(?:Mr|Mrs|Ms|Dr|St|Sts|Ste|Col|Lt|Lieut|Capt|Gen|Genl|Gov|Rev|Hon|Sgt|Sergt|Maj|"
        r"Corp|Adm|Com|Pres|Sen|Rep|Prof|Fr|Sr|Sra|Jr|Esq|Messrs|Mt|Ft|Co|Inc|Ltd|vs|ca|No|"
        r"Vol|vol|Lat|lat|Long|long|etc|Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|pp|ch|fig|ed|al|"
        r"viz|cf|op|cit)\.",
        _mask_dots,
        protected,
    )
    results: list[tuple[int, int, str]] = []
    start = 0
    for m in re.finditer(r'(?<=[.!?])(?:["\'\)\]]*)\s+(?=[A-Z"\'\[\(])', protected):
        end = m.start()
        raw_slice = text[start:end].strip()
        if raw_slice:
            lead = len(text[start:end]) - len(text[start:end].lstrip())
            results.append((start + lead, end, raw_slice))
        start = m.end()
    tail = text[start:].strip()
    if tail:
        lead = len(text[start:]) - len(text[start:].lstrip())
        results.append((start + lead, len(text), tail))
    return results


def light_stem(w: str) -> str:
    w = w.lower()
    if w in ("morning", "evening", "nothing", "something", "everything", "anything"):
        return w
    for suf in ("ing", "ed", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def content_words(text: str) -> set[str]:
    norm = normalize_quotes(text).lower()
    words = WORD_RE.findall(norm)
    return {light_stem(w) for w in words if len(w) > 3 and w not in STOPWORDS}


def expand_subtext_terms(subtext_raw: str) -> tuple[str, set[str]]:
    """
    Parse `Elias fears losing Alvarado | synonyms: afraid, lost, dread`
    and expand each non-stopword via light stem + IRREGULAR_FAMILIES.
    """
    parts = subtext_raw.split("|", 1)
    core = parts[0].strip()
    extra_syn = ""
    if len(parts) == 2:
        extra_syn = re.sub(r"^\s*synonyms?\s*:\s*", "", parts[1], flags=re.IGNORECASE)

    tokens = WORD_RE.findall(normalize_quotes(f"{core} {extra_syn}").lower())
    expanded: set[str] = set()
    for tok in tokens:
        if len(tok) <= 3 or tok in STOPWORDS:
            continue
        expanded.add(tok)
        stem = light_stem(tok)
        if len(stem) >= 4:
            expanded.add(stem)
        if tok in IRREGULAR_FAMILIES:
            expanded |= IRREGULAR_FAMILIES[tok]
        elif stem in IRREGULAR_FAMILIES:
            expanded |= IRREGULAR_FAMILIES[stem]
    return core, expanded


def verb_stem_match(v1: str, v2: str) -> bool:
    """Check whether v2 is an inflected/past form of base verb v1 (e.g., look -> looked, see -> saw)."""
    a, b = v1.lower(), v2.lower()
    if a == b:
        return True
    if b in (a + "ed", a + "d", a + "s", a + "es", a + a[-1] + "ed"):
        return True
    if a.endswith("y") and b == a[:-1] + "ied":
        return True
    irregular_pairs = {
        ("see", "saw"), ("hear", "heard"), ("speak", "spoke"), ("tell", "told"), ("say", "said"),
        ("give", "gave"), ("take", "took"), ("make", "made"), ("keep", "kept"), ("leave", "left"),
        ("hold", "held"), ("bring", "brought"), ("buy", "bought"), ("fight", "fought"),
        ("think", "thought"), ("find", "found"), ("stand", "stood"), ("ride", "rode"),
        ("write", "wrote"), ("read", "read"), ("come", "came"), ("go", "went"), ("know", "knew"),
        ("feel", "felt"), ("choose", "chose"), ("draw", "drew"), ("run", "ran"), ("pay", "paid"),
        ("break", "broke"), ("rise", "rose"), ("fall", "fell"), ("begin", "began"), ("drive", "drove"),
        ("grow", "grew"), ("lead", "led"), ("meet", "met"), ("send", "sent"), ("sell", "sold"),
        ("spend", "spent"), ("strike", "struck"), ("swear", "swore"), ("throw", "threw"),
        ("wear", "wore"), ("win", "won"), ("build", "built"), ("catch", "caught"), ("deal", "dealt"),
        ("forget", "forgot"), ("hide", "hid"), ("lose", "lost"), ("mean", "meant"), ("seek", "sought"),
        ("sit", "sat"), ("sleep", "slept"), ("steal", "stole"), ("teach", "taught"), ("tear", "tore"),
    }
    return (a, b) in irregular_pairs


VERB_CONTRAST_PAIRS = {
    ("ask", "demanded"), ("asked", "demanded"), ("ask", "took"), ("asked", "took"),
    ("beg", "demanded"), ("begged", "demanded"), ("request", "demanded"), ("requested", "demanded"),
    ("want", "needed"), ("wanted", "needed"), ("need", "wanted"), ("needed", "wanted"),
    ("look", "stared"), ("looked", "stared"), ("look", "watched"), ("looked", "watched"),
    ("speak", "talked"), ("spoke", "talked"), ("talk", "spoke"), ("talked", "spoke"),
    ("listen", "heard"), ("listened", "heard"), ("fear", "dreaded"), ("feared", "dreaded"),
    ("trust", "counted"), ("trusted", "counted"), ("wait", "watched"), ("waited", "watched"),
    ("know", "understood"), ("knew", "understood"), ("see", "noticed"), ("saw", "noticed"),
    ("write", "signed"), ("wrote", "signed"), ("pay", "bought"), ("paid", "bought"),
    ("keep", "held"), ("kept", "held"), ("hope", "expected"), ("hoped", "expected"),
    ("offer", "gave"), ("offered", "gave"), ("seek", "found"), ("sought", "found"),
}


def verb_contrast_match(v1: str, v2: str) -> bool:
    return (v1.lower(), v2.lower()) in VERB_CONTRAST_PAIRS


def spans_overlap(span: tuple[int, int], seen: list[tuple[int, int]]) -> bool:
    s, e = span
    return any(s < pe and ps < e for ps, pe in seen)


def sentence_for_offset(
    sents: list[tuple[int, int, str]], offset: int, fallback: str
) -> tuple[int, str]:
    for s_off, e_off, s_txt in sents:
        if s_off <= offset <= e_off:
            return s_off, s_txt
    return 0, fallback


def is_dialogue_adjacent(
    m_start: int, m_end: int, norm_text: str, dialogues: list[tuple[int, str]]
) -> bool:
    if not dialogues:
        return False
    if '"' in norm_text[m_start:m_end]:
        return False
    for d_off, d_txt in dialogues:
        q_open = d_off - 1
        q_close = d_off + len(d_txt)
        if q_close < m_start and (m_start - q_close) <= 45:
            if not re.search(r"[.!?;]", norm_text[q_close + 1 : m_start]):
                return True
        if m_end <= q_open and (q_open - m_end) <= 35:
            if not re.search(r"[.!?;]", norm_text[m_end:q_open]):
                return True
    return False


def _seg_has_finite_verb(seg: str) -> bool:
    if PAST_VERB_HINT_RE.search(seg) or FINITE_AUX_RE.search(seg):
        return True
    words = list(WORD_RE.finditer(seg))
    for i, wm in enumerate(words):
        w = wm.group(0).lower()
        if len(w) >= 5 and w.endswith("ed") and w not in _NON_VERB_ED_WORDS:
            prev_w = words[i - 1].group(0).lower() if i > 0 else ""
            if prev_w in _STRICT_DETERMINERS:
                continue
            if i == 0 and i + 1 < len(words):
                nxt = words[i + 1].group(0).lower()
                if nxt not in _NON_NOUN_AFTER_VERB:
                    continue
            return True
    return False


def has_polysyndeton_chain(s_txt: str) -> bool:
    if POLYSYNDETON_COMMA_CHAIN_RE.search(s_txt):
        return True
    for m in POLYSYNDETON_TIGHT_RE.finditer(s_txt):
        seg1, seg2, seg3 = m.group(1), m.group(2), m.group(3)
        if POLYSYNDETON_SUBORD_RE.search(seg1) or POLYSYNDETON_SUBORD_RE.search(seg2):
            continue
        v1 = _seg_has_finite_verb(seg1)
        v2 = _seg_has_finite_verb(seg2)
        v3 = _seg_has_finite_verb(seg3)
        # Parallel item chain (no finite verbs in gaps) OR parallel clause chain (all 3 have verbs)
        if (not v1 and not v2) or (v1 and v2 and v3):
            return True
    return False


def _is_triad_verb_item(item: str) -> tuple[bool, bool]:
    """Return (is_verb_item, is_multiword_or_past_verb)."""
    toks = WORD_RE.findall(item)
    if not toks:
        return False, False
    w0 = toks[0].lower()
    if PAST_VERB_HINT_RE.fullmatch(w0):
        return True, True
    if len(w0) >= 5 and w0.endswith("ed") and w0 not in _NON_VERB_ED_WORDS:
        if len(toks) == 1:
            return True, False
        if toks[1].lower() in _NON_NOUN_AFTER_VERB:
            return True, True
    return False, False


def _trim_triad_item1(item1: str, start_off: int, narration: str, allow_det: bool) -> tuple[str, int]:
    """Trim leading non-item or verb tokens accidentally swallowed into item 1."""
    toks = list(WORD_RE.finditer(item1))
    if len(toks) <= 1:
        return item1, start_off
    cut = 0
    while cut < len(toks) - 1:
        w = toks[cut].group(0).lower()
        is_verb = bool(
            PAST_VERB_HINT_RE.fullmatch(w)
            or FINITE_AUX_RE.fullmatch(w)
            or TIMELESS_PRESENT_RE.fullmatch(w)
            or (len(w) >= 5 and w.endswith("ed") and w not in _NON_VERB_ED_WORDS)
        )
        if w in TRIAD_NON_ITEM_WORDS or is_verb or (not allow_det and w in _STRICT_DETERMINERS):
            cut += 1
        else:
            break
    if cut == 0:
        return item1, start_off
    rel = toks[cut].start()
    idx_in_narr = narration.find(item1, start_off)
    new_start = (idx_in_narr + rel) if idx_in_narr != -1 else (start_off + rel)
    return item1[rel:].strip(), new_start


def _trim_triad_item3(item3: str, end_off: int) -> tuple[str, int]:
    """Trim trailing non-item or finite-verb tokens accidentally swallowed into mid-sentence item 3."""
    toks = list(WORD_RE.finditer(item3))
    if len(toks) <= 1:
        return item3, end_off
    keep = len(toks)
    while keep > 1:
        w = toks[keep - 1].group(0).lower()
        is_verb = bool(
            PAST_VERB_HINT_RE.fullmatch(w)
            or FINITE_AUX_RE.fullmatch(w)
            or TIMELESS_PRESENT_RE.fullmatch(w)
            or (len(w) >= 5 and w.endswith("ed") and w not in _NON_VERB_ED_WORDS)
        )
        if w in TRIAD_NON_ITEM_WORDS or is_verb:
            keep -= 1
        else:
            break
    if keep == len(toks):
        return item3, end_off
    trimmed_len = len(item3) - toks[keep - 1].end()
    return item3[: toks[keep - 1].end()].strip(), end_off - trimmed_len


def _triad_items_valid(items: list[str], allow_det: bool = True) -> bool:
    if len(items) != 3:
        return False
    if items[1][0].isupper() and items[2][0].isupper():
        return False
    verb_count = 0
    for idx, it in enumerate(items):
        toks = WORD_RE.findall(it)
        if not toks:
            return False
        for t in toks:
            tl = t.lower()
            if tl in TRIAD_NON_ITEM_WORDS:
                return False
            if not allow_det and tl in _STRICT_DETERMINERS:
                return False
        is_v, is_strong_v = _is_triad_verb_item(it)
        if is_v:
            verb_count += 1
        if idx >= 1 and is_strong_v:
            return False
        if idx >= 1 and len(toks) >= 2:
            for j in range(1, len(toks)):
                tl = toks[j].lower()
                prev_tl = toks[j - 1].lower()
                if FINITE_AUX_RE.fullmatch(tl):
                    return False
                if PAST_VERB_HINT_RE.fullmatch(tl):
                    if prev_tl in _STRICT_DETERMINERS and j + 1 < len(toks) and toks[j + 1].lower() not in _NON_NOUN_AFTER_VERB:
                        continue
                    return False
                if len(tl) >= 5 and tl.endswith("ed") and tl not in _NON_VERB_ED_WORDS:
                    if prev_tl in _STRICT_DETERMINERS:
                        continue
                    if j + 1 < len(toks) and toks[j + 1].lower() not in _NON_NOUN_AFTER_VERB:
                        continue
                    return False
    if verb_count >= 2:
        return False
    return True


def is_verbless_fragment(s_txt: str, wcount: int, max_words: int = 7) -> bool:
    if wcount == 0 or wcount > max_words:
        return False
    stripped = s_txt.strip()
    if not stripped or stripped[-1] not in ".!?":
        return False
    if LOG_OR_HEADING_RE.search(stripped):
        return False
    if stripped.endswith("?") and _RHETORICAL_Q_RE.match(stripped):
        return False
    if TIMELESS_PRESENT_RE.search(stripped) or FINITE_AUX_RE.search(stripped) or _PRONOUN_PRESENT_FINITE_RE.search(stripped):
        return False
    if wcount >= 2 and _NARRATIVE_IMPERATIVE_RE.match(stripped):
        return False

    words = list(WORD_RE.finditer(stripped))
    if not words:
        return False

    # Bare or adverb-only-preceded participle opener has no grammatical subject
    skip_indices: set[int] = set()
    lead_idx = 0
    while lead_idx < len(words):
        raw_w = words[lead_idx].group(0)
        lw = raw_w.lower()
        if lw in _PARTICIPLE_LEAD_ADVS or (
            len(lw) >= 5 and lw.endswith("ly") and (lead_idx == 0 or not raw_w[0].isupper())
        ):
            lead_idx += 1
        else:
            break
    if lead_idx < len(words):
        cand = words[lead_idx].group(0).lower()
        if (len(cand) >= 5 and cand.endswith("ed") and cand not in _NON_VERB_ED_WORDS) or cand in _PAST_PARTICIPLE_IRREG:
            skip_indices.add(lead_idx)

    # Passive-participle-after-nothing/no-noun fragments ("Nothing left.", "No word spoken.")
    pm = _NO_SUBJ_PASSIVE_FRAG_RE.match(stripped)
    if pm:
        pm_end = pm.end()
        for idx_w, wm in enumerate(words):
            if wm.end() == pm_end:
                skip_indices.add(idx_w)
                break

    for idx_w, wm in enumerate(words):
        if idx_w in skip_indices:
            continue
        w = wm.group(0).lower()
        prev_w = words[idx_w - 1].group(0).lower() if idx_w > 0 else ""
        if prev_w in ("to", "be", "being"):
            continue
        if PAST_VERB_HINT_RE.fullmatch(w):
            if prev_w in _STRICT_DETERMINERS and idx_w + 1 < len(words):
                nxt = words[idx_w + 1].group(0).lower()
                if nxt not in _NON_NOUN_AFTER_VERB:
                    continue
            return False
        if len(w) >= 5 and w.endswith("ed") and w not in _NON_VERB_ED_WORDS:
            if prev_w in _STRICT_DETERMINERS:
                continue
            if idx_w + 1 < len(words):
                nxt = words[idx_w + 1].group(0).lower()
                between = stripped[words[idx_w - 1].end() : wm.start()] if idx_w > 0 else ""
                if ("," in between or prev_w in _ATTR_MOD_BEFORE_ED) and nxt not in _NON_NOUN_AFTER_VERB:
                    continue
            return False

    return True


def parse_document(raw: str, default_layer: str, default_year: int | None) -> list[dict[str, Any]]:
    lines = raw.splitlines()
    scenes: list[dict[str, Any]] = []
    cur_scene: dict[str, Any] = {
        "title": "(Opening / Full File)",
        "start_line": 1,
        "subtexts": [],
        "paragraphs": [],
    }
    cur_layer = default_layer
    cur_year = default_year
    pending_ok: dict[str, tuple[int, str]] = {}
    in_code = False
    in_frontmatter = False
    in_comment = False
    buf_lines: list[tuple[int, str]] = []
    para_ok: dict[str, tuple[int, str]] = {}

    def flush_para() -> None:
        nonlocal buf_lines, para_ok
        if not buf_lines:
            return
        line_starts: list[tuple[int, int]] = []
        parts: list[str] = []
        off = 0
        for ln, txt in buf_lines:
            line_starts.append((ln, off))
            parts.append(txt)
            off += len(txt) + 1
        cur_scene["paragraphs"].append({
            "layer": cur_layer,
            "year": cur_year,
            "lint_ok": dict(para_ok),
            "line_starts": line_starts,
            "text": " ".join(parts),
        })
        buf_lines = []
        para_ok = {}

    def start_new_scene(title: str, line_no: int) -> None:
        nonlocal cur_scene
        flush_para()
        if cur_scene["paragraphs"] or cur_scene["subtexts"]:
            scenes.append(cur_scene)
        cur_scene = {
            "title": title,
            "start_line": line_no,
            "subtexts": [],
            "paragraphs": [],
        }

    for idx, raw_line in enumerate(lines, start=1):
        s = raw_line.strip()

        # Skip TOML chapter frontmatter delimited by +++ ... +++
        if idx == 1 and s == "+++":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if s == "+++":
                in_frontmatter = False
            continue

        # Skip multiline HTML comment blocks (e.g. manuscript scene records),
        # while still harvesting `unsaid:` lines for subtext leak checking.
        if in_comment:
            if "-->" in s:
                before_end = s.split("-->", 1)[0].strip()
                um = UNSAID_RECORD_RE.match(before_end)
                if um and um.group(1).strip():
                    cur_scene["subtexts"].append((idx, um.group(1).strip()))
                in_comment = False
            else:
                um = UNSAID_RECORD_RE.match(s)
                if um and um.group(1).strip():
                    cur_scene["subtexts"].append((idx, um.group(1).strip()))
            continue

        if s.startswith("```"):
            flush_para()
            in_code = not in_code
            continue
        if in_code:
            continue

        # Native manuscript scene header: § <slug> · <voice> · <when>
        scm = SCENE_LINE_RE.match(s)
        if scm:
            slug = scm.group(1).strip()
            voice = scm.group(2).strip().lower()
            when = scm.group(3).strip()
            start_new_scene(f"{slug} ({voice} · {when})", idx)
            if voice == "chronicler":
                cur_layer = "chronicler"
            elif voice == "document":
                cur_layer = "document"
            else:
                cur_layer = "pov"
            years_found = re.findall(r"\b(\d{4})\b", when)
            if years_found:
                # For chronicler scenes like 1846/1922, the writing year is the last year.
                cur_year = int(years_found[-1] if cur_layer == "chronicler" else years_found[0])
            else:
                cur_year = default_year
            continue

        lm = LAYER_TAG_RE.search(s)
        if lm:
            flush_para()
            cur_layer = lm.group(1).lower()
            continue

        ym = YEAR_TAG_RE.search(s)
        if ym:
            flush_para()
            cur_year = int(ym.group(1))
            continue

        sm = SUBTEXT_TAG_RE.search(s)
        if sm:
            flush_para()
            cur_scene["subtexts"].append((idx, sm.group(1).strip()))
            continue

        okm = LINT_OK_TAG_RE.search(s)
        if okm:
            # Can sit standalone before a paragraph OR inline at end of a line
            rule_name = okm.group(1).lower()
            reason = okm.group(2).strip()
            s_without = LINT_OK_TAG_RE.sub("", s).strip()
            if not s_without:
                pending_ok[rule_name] = (idx, reason)
                continue
            else:
                para_ok[rule_name] = (idx, reason)
                s = s_without

        if s.startswith("<!--"):
            flush_para()
            if "-->" not in s:
                in_comment = True
            continue

        if s.startswith("### ") or s.startswith("## "):
            start_new_scene(s.lstrip("#").strip(), idx)
            continue

        if s in ("---", "* * *", "***"):
            start_new_scene(f"Scene break (L{idx})", idx)
            continue

        if not s or s.startswith("#") or s.startswith("|"):
            flush_para()
            continue

        if s.startswith(">"):
            inner = s.lstrip(">").strip()
            if not inner or inner.startswith("[!") or inner.startswith("—") or inner.startswith("*—"):
                flush_para()
                continue
            s = inner

        if not buf_lines and pending_ok:
            para_ok.update(pending_ok)
            pending_ok = {}

        buf_lines.append((idx, s))

    flush_para()
    if cur_scene["paragraphs"] or cur_scene["subtexts"] or not scenes:
        scenes.append(cur_scene)
    return scenes


def build_micro_gesture_regex(rules: dict[str, Any]) -> re.Pattern[str]:
    parts = "|".join(re.escape(w) for w in rules["micro_gestures"]["body_parts"])
    verbs = "|".join(re.escape(w) for w in rules["micro_gestures"]["state_verbs"])
    return re.compile(
        rf"\b(?:(?:{parts})\b(?:\s+[a-z'-]+){{0,4}}\s+\b(?:{verbs})\b"
        rf"|\b(?:{verbs})\b(?:\s+[a-z'-]+){{0,3}}\s+\b(?:{parts})\b)",
        re.IGNORECASE,
    )


def analyze_file(
    path: Path,
    rules: dict[str, Any],
    default_layer: str = "pov",
    default_year: int | None = None,
    cli_subtexts: list[str] | None = None,
) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")

    inferred_layer = default_layer
    fname = path.name.lower()
    if default_layer == "pov":
        if "chronicler" in fname:
            inferred_layer = "chronicler"
        elif "document" in fname or "letter" in fname:
            inferred_layer = "document"

    scenes = parse_document(raw, inferred_layer, default_year)
    if cli_subtexts and scenes:
        for st in cli_subtexts:
            scenes[0]["subtexts"].append((0, st))

    micro_gesture_re = build_micro_gesture_regex(rules)
    concrete_allow = {w.lower() for w in rules["abstract_suffix_allowlist"]["words"]}

    findings: list[dict[str, Any]] = []
    suppressions: list[dict[str, Any]] = []
    timeless_queue: list[dict[str, Any]] = []
    closing_table: list[dict[str, Any]] = []

    all_words: list[str] = []
    abstract_nouns: list[str] = []
    sentence_lengths: list[int] = []
    em_dash_narrative = 0
    em_dash_dialogue_cut = 0
    other_dash_narrative = 0
    triad_count = 0
    total_paragraphs = 0
    semicolons = 0
    colons = 0

    def record(para_ok: dict[str, tuple[int, str]], item: dict[str, Any]) -> None:
        rule = item["rule"]
        if rule in para_ok:
            ok_line, reason = para_ok[rule]
            suppressions.append({
                "line": item["line"],
                "ok_line": ok_line,
                "rule": rule,
                "reason": reason,
                "detail": item["detail"],
            })
            return
        findings.append(item)

    for scene in scenes:
        scene_words = 0
        scene_paras = scene["paragraphs"]
        scene_subtext_specs: list[tuple[str, set[str]]] = []
        for _sline, stext in scene["subtexts"]:
            core, expanded = expand_subtext_terms(stext)
            if expanded:
                scene_subtext_specs.append((core, expanded))

        for para in scene_paras:
            total_paragraphs += 1
            layer = para["layer"]
            year = para["year"]
            para_ok = para["lint_ok"]
            text = para["text"]
            norm_text = normalize_quotes(text)
            line_starts = para["line_starts"]
            narration, dialogues = strip_quoted_dialogue(text)

            p_words = WORD_RE.findall(norm_text)
            all_words.extend(p_words)
            scene_words += len(p_words)
            semicolons += narration.count(";")
            colons += narration.count(":")

            for m in ABSTRACT_SUFFIX_RE.finditer(norm_text):
                if m.group(1).lower() not in concrete_allow:
                    abstract_nouns.append(m.group(1))

            # S19: Subtext leak check (stemmed + irregular + synonyms)
            for core, sterms in scene_subtext_specs:
                for m in WORD_RE.finditer(norm_text):
                    w = m.group(0).lower()
                    if w in sterms or light_stem(w) in sterms:
                        record(para_ok, {
                            "line": offset_to_line(line_starts, m.start()),
                            "rule": "subtext_leak",
                            "severity": "warn",
                            "detail": f"subtext keyword '{m.group(0)}' matches subtext '{core}'",
                            "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                        })

            # S10a: Hard off-page design jargon in ALL layers
            for term in rules["hard_jargon_always"]["terms"]:
                for m in re.finditer(rf"\b{re.escape(term)}\b", norm_text, re.IGNORECASE):
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "hard_jargon",
                        "severity": "error",
                        "detail": f"off-page/modern jargon: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                    })

            full_sents = split_sentences_with_offsets(norm_text)

            # S10c: Dated vocabulary — check POV and Document layers; exempt Chronicler (writes in 2026)
            if layer != "chronicler":
                for dr in rules.get("dated_vocabulary", {}).get("rules", []):
                    term = dr["term"]
                    earliest = int(dr["earliest_year"])
                    safe_re = dr.get("safe_context", "")
                    unsafe_re = dr.get("unsafe_context", "")
                    for m in re.finditer(rf"\b{re.escape(term)}\b", norm_text, re.IGNORECASE):
                        if year is not None and year >= earliest:
                            continue
                        _s_off, s_ctx = sentence_for_offset(full_sents, m.start(), norm_text)
                        is_unsafe = bool(unsafe_re and re.search(unsafe_re, s_ctx, re.IGNORECASE))
                        is_safe = bool(safe_re and re.search(safe_re, s_ctx, re.IGNORECASE))
                        if is_safe and not is_unsafe:
                            continue
                        sev = "error" if (year is not None and year < earliest) else "warn"
                        yr_note = (
                            f" (scene year {year} < {earliest})"
                            if year is not None
                            else f" (no <!-- year: YYYY --> set; earliest {earliest})"
                        )
                        record(para_ok, {
                            "line": offset_to_line(line_starts, m.start()),
                            "rule": "dated_vocabulary",
                            "severity": sev,
                            "detail": dr["message"] + yr_note,
                            "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                        })

            # Layer 3 (primary documents) is exempt from Layer 1/2 narrative style rules
            if layer == "document":
                continue

            # S15: Tourist foreign filler inside English dialogue
            for d_off, d_txt in dialogues:
                for m in TOURIST_FOREIGN_RE.finditer(d_txt):
                    record(para_ok, {
                        "line": offset_to_line(line_starts, d_off + m.start()),
                        "rule": "tourist_foreign_filler",
                        "severity": "warn",
                        "detail": f"tourist foreign filler in dialogue: '{m.group(0).strip()}'",
                        "snippet": d_txt[max(0, m.start() - 20) : m.end() + 30].strip(),
                    })

            # S02: Narrative dashes (em-dash, --, non-range en-dash, single spaced hyphen)
            for _m in re.finditer(r'—"', norm_text):
                em_dash_dialogue_cut += 1
            for m in re.finditer(r"—", narration):
                em_dash_narrative += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "narrative_dash",
                    "severity": "error",
                    "detail": "narrative em-dash outside interrupted dialogue",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                })
            for m in re.finditer(r"--", narration):
                other_dash_narrative += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "narrative_dash",
                    "severity": "error",
                    "detail": "double-hyphen ('--') used as narrative dash",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                })
            for m in re.finditer(r"(?<!\d)\u2013(?!\d)", narration):
                other_dash_narrative += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "narrative_dash",
                    "severity": "error",
                    "detail": "en-dash used as narrative dash",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                })
            for m in re.finditer(r"(?<!-)[ \t]+-[ \t]+(?!-)", narration):
                left = norm_text[: m.start()].rstrip()
                right = norm_text[m.end() :].lstrip()
                if not left or not right:
                    continue
                if left[-1].isdigit() and right[0].isdigit():
                    continue
                other_dash_narrative += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "narrative_dash",
                    "severity": "error",
                    "detail": "spaced hyphen (' - ') used as narrative dash",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                })

            # S03: Ellipses in narration (including spaced-period '. . .')
            for m in re.finditer(r"(?:\.{3,}|\u2026|\.(?:\s+\.){2,})", narration):
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "narration_ellipsis",
                    "severity": "warn",
                    "detail": "ellipsis in narration (dramatic-reveal disguise)",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 30].strip(),
                })

            # S08a: Banned adverbs & unambiguous phrase variants (NARRATION ONLY)
            seen_adverb_spans: list[tuple[int, int]] = []
            adverb_terms = list(rules["narration_banned_adverbs"]["terms"]) + list(
                rules["narration_banned_adverbs"].get("phrase_variants", [])
            )
            banned_adv_sev = rules["narration_banned_adverbs"].get("severity", "error")
            for term in adverb_terms:
                for m in re.finditer(rf"\b{re.escape(term)}\b", narration, re.IGNORECASE):
                    if spans_overlap(m.span(), seen_adverb_spans):
                        continue
                    seen_adverb_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "banned_adverb",
                        "severity": banned_adv_sev,
                        "detail": f"banned narration adverb/modifier: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                    })
            stock_adv_sec = rules.get("narration_stock_manner_adverbs", {})
            stock_adv_sev = stock_adv_sec.get("severity", "warn")
            for term in stock_adv_sec.get("terms", []):
                for m in re.finditer(rf"\b{re.escape(term)}\b", narration, re.IGNORECASE):
                    if spans_overlap(m.span(), seen_adverb_spans):
                        continue
                    seen_adverb_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "banned_adverb",
                        "severity": stock_adv_sev,
                        "detail": f"stock narration manner adverb: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                    })

            # S08b: Dead idioms & clichés (NARRATION ONLY — lexicon + structural)
            seen_idiom_spans: list[tuple[int, int]] = []
            for term in rules["dead_idioms_and_cliches"]["terms"]:
                for m in re.finditer(rf"\b{re.escape(term)}\b", narration, re.IGNORECASE):
                    if spans_overlap(m.span(), seen_idiom_spans):
                        continue
                    seen_idiom_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "dead_idiom",
                        "severity": "error",
                        "detail": f"dead idiom / cliché: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                    })
            for m in DEAD_IDIOM_STRUCTURAL_RE.finditer(narration):
                if spans_overlap(m.span(), seen_idiom_spans):
                    continue
                seen_idiom_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "dead_idiom",
                    "severity": "error",
                    "detail": f"dead idiom / cliché: '{m.group(0)}'",
                    "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                })

            # S14: Adverbial & manner speech tags (dialogue-quote-adjacent NARRATION ONLY)
            seen_tag_spans: list[tuple[int, int]] = []
            if dialogues:
                for m in ADVERBIAL_SPEECH_TAG_RE.finditer(narration):
                    adv = m.group(1)
                    if adv[0].isupper() or adv.lower() in SAFE_LY_WORDS:
                        continue
                    if not is_dialogue_adjacent(m.start(), m.end(), norm_text, dialogues):
                        continue
                    if spans_overlap(m.span(), seen_tag_spans):
                        continue
                    seen_tag_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "adverbial_speech_tag",
                        "severity": "warn",
                        "detail": f"adverbial speech tag: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 30].strip(),
                    })
                for m in PRE_ADVERB_SPEECH_TAG_RE.finditer(narration):
                    adv = m.group(1)
                    if adv[0].isupper() or adv.lower() in SAFE_LY_WORDS:
                        continue
                    if not is_dialogue_adjacent(m.start(), m.end(), norm_text, dialogues):
                        continue
                    if spans_overlap(m.span(), seen_tag_spans):
                        continue
                    seen_tag_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "adverbial_speech_tag",
                        "severity": "warn",
                        "detail": f"adverbial speech tag: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 30].strip(),
                    })
                for m in MANNER_SPEECH_TAG_RE.finditer(narration):
                    w1 = (m.group(1) or "").lower()
                    w2 = m.group(2).lower()
                    if w2 not in SPEECH_MANNER_NOUNS and w1 not in SPEECH_MANNER_NOUNS:
                        continue
                    if not is_dialogue_adjacent(m.start(), m.end(), norm_text, dialogues):
                        continue
                    if spans_overlap(m.span(), seen_tag_spans):
                        continue
                    seen_tag_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "adverbial_speech_tag",
                        "severity": "warn",
                        "detail": f"manner speech tag: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 30) : m.end() + 30].strip(),
                    })

            # S16: Summary transition openers (first or second pure-narration sentence of paragraph)
            for fs_off, fs_end, fs_txt in full_sents[:2]:
                if '"' in fs_txt:
                    continue
                if narration[fs_off:fs_end].strip() != fs_txt.strip():
                    continue
                stm = SUMMARY_TRANSITION_RE.search(fs_txt.lstrip())
                if stm:
                    record(para_ok, {
                        "line": offset_to_line(line_starts, fs_off + stm.start()),
                        "rule": "summary_transition",
                        "severity": "warn",
                        "detail": f"summary transition opener: '{stm.group(0)}'",
                        "snippet": fs_txt[:120],
                    })
                    break

            # S18: Layer 2 Chronicler tells
            if layer == "chronicler":
                seen_chr_spans: list[tuple[int, int]] = []
                for term in rules["chronicler_tells"]["terms"]:
                    for m in re.finditer(rf"\b{re.escape(term)}\b", narration, re.IGNORECASE):
                        if spans_overlap(m.span(), seen_chr_spans):
                            continue
                        seen_chr_spans.append(m.span())
                        record(para_ok, {
                            "line": offset_to_line(line_starts, m.start()),
                            "rule": "chronicler_tell",
                            "severity": "warn",
                            "detail": f"Chronicler essay tell: '{m.group(0)}'",
                            "snippet": norm_text[max(0, m.start() - 30) : m.end() + 40].strip(),
                        })
                for m in CHRONICLER_FRAMING_RE.finditer(narration):
                    if spans_overlap(m.span(), seen_chr_spans):
                        continue
                    seen_chr_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "chronicler_tell",
                        "severity": "warn",
                        "detail": f"Chronicler essay tell: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 20) : m.end() + 40].strip(),
                    })

            # S10b: Context-sensitive anachronisms (warn only outside safe context)
            for s_off, _e_off, s_txt in full_sents:
                for rule_obj in rules["context_sensitive_anachronisms"]["rules"]:
                    term = rule_obj["term"]
                    if re.search(rf"\b{re.escape(term)}\b", s_txt, re.IGNORECASE):
                        safe_re = rule_obj["safe_context"]
                        if safe_re and re.search(safe_re, s_txt, re.IGNORECASE):
                            continue
                        m = re.search(rf"\b{re.escape(term)}\b", s_txt, re.IGNORECASE)
                        record(para_ok, {
                            "line": offset_to_line(line_starts, s_off + (m.start() if m else 0)),
                            "rule": "context_anachronism",
                            "severity": "warn",
                            "detail": rule_obj["message"],
                            "snippet": s_txt[:140],
                        })

            # S01: Negative parallelism (precision-tuned Tier B tripwire)
            seen_not_but_spans: list[tuple[int, int]] = []
            for m in NOT_BUT_EXPLICIT_RE.finditer(narration):
                seen_not_but_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "not_but_staging",
                    "severity": "warn",
                    "detail": f"negative-parallelism staging: '{m.group(0).strip()}'",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                })
            for m in NOT_BUT_COPULA_RE.finditer(narration):
                if spans_overlap(m.span(), seen_not_but_spans):
                    continue
                before = narration[max(0, m.start() - 10) : m.start()].lower()
                if re.search(r"\bthere\s+$", before):
                    continue
                first_x = m.group(1).strip().split()[0].lower()
                first_y = m.group(2).strip().lower()
                if first_x in NOT_BUT_CONCESSION_X or first_y in NOT_BUT_CLAUSE_Y:
                    continue
                seen_not_but_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "not_but_staging",
                    "severity": "warn",
                    "detail": f"negative-parallelism staging: '{m.group(0).strip()}'",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                })
            for m in NO_BUT_STAGING_RE.finditer(narration):
                if spans_overlap(m.span(), seen_not_but_spans):
                    continue
                first_x = m.group(1).strip().split()[0].lower()
                first_y = m.group(2).strip().lower()
                if first_x in NO_BUT_SAFE_X or first_y in NOT_BUT_CLAUSE_Y:
                    continue
                seen_not_but_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "not_but_staging",
                    "severity": "warn",
                    "detail": f"negative-parallelism staging: '{m.group(0).strip()}'",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                })
            for m in LESS_THAN_RE.finditer(narration):
                if spans_overlap(m.span(), seen_not_but_spans):
                    continue
                has_art = bool(m.group(1))
                noun1 = m.group(2).lower()
                noun2 = m.group(3).lower()
                if noun1 in CONCRETE_QUANTITIES or noun1 in LESS_THAN_SKIP_X:
                    continue
                if not has_art and noun1.endswith(LESS_THAN_ADJ_SUFFIXES):
                    continue
                if noun2 in LESS_THAN_SKIP_Y:
                    continue
                seen_not_but_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "not_but_staging",
                    "severity": "warn",
                    "detail": f"negative-parallelism staging: '{m.group(0).strip()}'",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                })
            for m in RHETORICAL_NO_RE.finditer(narration):
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "rhetorical_no",
                    "severity": "warn",
                    "detail": "rhetorical 'X? No. Y.' staging",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                })

            # S03: Colon reveals & cleft drumrolls (skip quotations and 4+ item lists)
            seen_colon_spans: list[tuple[int, int]] = []
            for is_this_tpl, col_re in ((False, COLON_REVEAL_TEMPLATE_RE), (True, COLON_THIS_REVEAL_RE)):
                for m in col_re.finditer(narration):
                    if spans_overlap(m.span(), seen_colon_spans):
                        continue
                    colon_pos = norm_text.find(":", m.start(), m.end())
                    if colon_pos == -1:
                        continue
                    after_colon_raw = norm_text[colon_pos + 1 :].lstrip()
                    if after_colon_raw.startswith(('"', "'")):
                        continue
                    post_clause = m.group(1).strip()
                    if post_clause.count(",") >= 3:
                        continue
                    if is_this_tpl and len(WORD_RE.findall(post_clause)) > 22:
                        continue
                    seen_colon_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "colon_reveal",
                        "severity": "warn",
                        "detail": f"dramatic colon reveal: '{m.group(0).strip()[:80]}'",
                        "snippet": norm_text[max(0, m.start() - 25) : m.end() + 20].strip(),
                    })
            for m in CLEFT_DRUMROLL_RE.finditer(narration):
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "cleft_drumroll",
                    "severity": "info",
                    "detail": f"cleft opener '{m.group(0)}' (allowed only if what follows redefines the noun)",
                    "snippet": norm_text[max(0, m.start()) : m.end() + 55].strip(),
                })

            # Layer 1 POV-specific checks (S04, S05, S06, S11)
            if layer == "pov":
                for m in FORWARD_FLASH_RE.finditer(narration):
                    if FORWARD_FLASH_BARE_WOULD_RE.match(m.group(0)):
                        s_off, s_ctx = sentence_for_offset(full_sents, m.start(), norm_text)
                        rel_start = max(0, m.start() - s_off)
                        pre_clause = s_ctx[max(0, rel_start - 70) : rel_start]
                        if ";" in pre_clause:
                            pre_clause = pre_clause.rsplit(";", 1)[-1]
                        if FORWARD_FLASH_CONDITIONAL_GUARD_RE.search(pre_clause):
                            continue
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "forward_flash",
                        "severity": "warn",
                        "detail": f"unapproved forward flash in POV narration: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 20) : m.end() + 40].strip(),
                    })
                for m in HEDGED_EMOTION_RE.finditer(narration):
                    approx = m.group(1).lower()
                    has_art = bool(m.group(2))
                    w1 = m.group(3).lower()
                    w2 = (m.group(4) or "").lower()
                    matched_emotion = ""
                    if w1 in EMOTION_STATE_NOUNS:
                        matched_emotion = w1
                    elif w2 and w2 in EMOTION_STATE_NOUNS and w1 not in HEDGED_NON_MODIFIERS:
                        matched_emotion = w2
                    if not matched_emotion:
                        continue
                    if approx in ("almost", "nearly", "not quite", "approaching") and not has_art:
                        if matched_emotion == "calm":
                            continue
                        if approx in ("almost", "nearly") and HEDGED_MODAL_BEFORE_RE.search(
                            narration[max(0, m.start() - 20) : m.start()]
                        ):
                            continue
                    if approx == "approaching" and matched_emotion == "calm":
                        continue
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "hedged_emotion",
                        "severity": "warn",
                        "detail": f"hedged emotion: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                    })

                seen_mg_spans: list[tuple[int, int]] = []

                def _record_mg(m: re.Match[str], label: str) -> None:
                    if spans_overlap(m.span(), seen_mg_spans):
                        return
                    if HAND_GRIP_PART_RE.search(m.group(0)):
                        _s_off, s_ctx = sentence_for_offset(full_sents, m.start(), norm_text)
                        if LITERAL_LABOR_CONTEXT_RE.search(s_ctx):
                            return
                    seen_mg_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "micro_gesture",
                        "severity": "warn",
                        "detail": f"{label}: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 25) : m.end() + 35].strip(),
                    })

                for m in micro_gesture_re.finditer(narration):
                    _record_mg(m, "micro-gesture tell")
                for m in MICRO_GESTURE_EXTENDED_RE.finditer(narration):
                    _record_mg(m, "micro-gesture tell")
                for phrase in rules["micro_gestures"].get("fixed_phrases", []):
                    for m in re.finditer(rf"\b{re.escape(phrase)}\b", narration, re.IGNORECASE):
                        _record_mg(m, "micro-gesture fixed phrase")
                for m in SET_DOWN_CARE_RE.finditer(narration):
                    _record_mg(m, "micro-gesture tell")

                seen_real_spans: list[tuple[int, int]] = []
                for m in REALIZATION_BEAT_RE.finditer(narration):
                    verb = m.group(1).lower()
                    comp = m.group(2).lower()
                    if comp == "that" and verb in ("understood", "recognized"):
                        after_that = narration[m.end() : m.end() + 60]
                        if DEMONSTRATIVE_CONCRETE_AFTER_THAT_RE.match(after_that):
                            continue
                    seen_real_spans.append(m.span())
                    record(para_ok, {
                        "line": offset_to_line(line_starts, m.start()),
                        "rule": "realization_beat",
                        "severity": "warn",
                        "detail": f"realization beat: '{m.group(0)}'",
                        "snippet": norm_text[max(0, m.start() - 15) : m.end() + 50].strip(),
                    })
                for real_re in (REALIZATION_DAWNED_RE, REALIZATION_GRASPED_OBJ_RE, REALIZATION_ONLY_THEN_RE):
                    for m in real_re.finditer(narration):
                        if spans_overlap(m.span(), seen_real_spans):
                            continue
                        seen_real_spans.append(m.span())
                        record(para_ok, {
                            "line": offset_to_line(line_starts, m.start()),
                            "rule": "realization_beat",
                            "severity": "warn",
                            "detail": f"realization beat: '{m.group(0)}'",
                            "snippet": norm_text[max(0, m.start() - 15) : m.end() + 50].strip(),
                        })

            # S09: Triads (exclude 4+ item lists; catch mixed-det, prepositional, colon/closing syndetic)
            for m in TRIAD_AND_RE.finditer(narration):
                before_txt = narration[: m.start()].rstrip()
                if before_txt.endswith(","):
                    continue
                triad_count += 1
            seen_triad_spans: list[tuple[int, int]] = []
            for m in TRIAD_ASYNDETIC_RE.finditer(narration):
                before_txt = narration[: m.start()].rstrip()
                after_txt = narration[m.end() :]
                if before_txt.endswith(",") or TRIAD_4PLUS_AFTER_RE.match(after_txt):
                    continue
                seen_triad_spans.append(m.span())
                triad_count += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"asyndetic triad: '{m.group(0)}'",
                    "snippet": norm_text[max(0, m.start() - 20) : m.end() + 30].strip(),
                })
            for m in TRIAD_MIXED_DET_RE.finditer(narration):
                if spans_overlap(m.span(), seen_triad_spans):
                    continue
                before_txt = narration[: m.start()].rstrip()
                after_txt = narration[m.end() :]
                if before_txt.endswith(",") or TRIAD_4PLUS_AFTER_RE.match(after_txt):
                    continue
                parts = [p.strip() for p in m.group(0).split(",")]
                if any(p.split()[0].lower() in TRIAD_CONNECTIVE_SKIP for p in parts if p):
                    continue
                seen_triad_spans.append(m.span())
                triad_count += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"mixed-determiner asyndetic triad: '{m.group(0)}'",
                    "snippet": norm_text[max(0, m.start() - 20) : m.end() + 30].strip(),
                })
            for m in TRIAD_PREP_RE.finditer(narration):
                if spans_overlap(m.span(), seen_triad_spans):
                    continue
                before_txt = narration[: m.start()].rstrip()
                after_txt = narration[m.end() :]
                prep_word = re.escape(m.group(1))
                if before_txt.endswith(",") or re.match(
                    rf"^\s*,\s*(?:and\s+|or\s+)?{prep_word}\b", after_txt, re.IGNORECASE
                ):
                    continue
                seen_triad_spans.append(m.span())
                triad_count += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"prepositional triad: '{m.group(0)}'",
                    "snippet": norm_text[max(0, m.start() - 20) : m.end() + 30].strip(),
                })
            for m in TRIAD_BARE_ASYNDETIC_RE.finditer(narration):
                item1, m_start = _trim_triad_item1(m.group(1).strip(), m.start(), narration, allow_det=False)
                span = (m_start, m.end())
                if spans_overlap(span, seen_triad_spans):
                    continue
                before_txt = narration[:m_start].rstrip()
                if before_txt.endswith(","):
                    continue
                items = [item1, m.group(2).strip(), m.group(3).strip()]
                if not _triad_items_valid(items, allow_det=False):
                    continue
                seen_triad_spans.append(span)
                triad_count += 1
                record(para_ok, {
                    "line": offset_to_line(line_starts, m_start),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"asyndetic triad: '{narration[m_start : m.end()].strip()}'",
                    "snippet": norm_text[max(0, m_start - 20) : m.end() + 30].strip(),
                })
            for m in TRIAD_COLON_SYNDETIC_RE.finditer(narration):
                if spans_overlap(m.span(), seen_triad_spans):
                    continue
                after_colon_raw = norm_text[m.start() + 1 :].lstrip()
                if after_colon_raw.startswith(('"', "'")):
                    continue
                seen_triad_spans.append(m.span())
                record(para_ok, {
                    "line": offset_to_line(line_starts, m.start()),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"colon-introduced syndetic triad: '{m.group(0).strip()}'",
                    "snippet": norm_text[max(0, m.start() - 25) : m.end() + 20].strip(),
                })
            for sm in TRIAD_SENT_SYNDETIC_RE.finditer(narration):
                item1, s_start = _trim_triad_item1(sm.group(1).strip(), sm.start(), narration, allow_det=True)
                span = (s_start, sm.end())
                if spans_overlap(span, seen_triad_spans):
                    continue
                before_txt = narration[:s_start].rstrip()
                if before_txt.endswith(","):
                    continue
                items = [item1, sm.group(2).strip(), sm.group(4).strip()]
                has_oxford = bool(sm.group(3))
                if not has_oxford:
                    # Without Oxford comma, require parallel determiner presence to avoid "<det> <noun>, <adj> and <adj>"
                    det_flags = [
                        WORD_RE.findall(it)[0].lower() in _STRICT_DETERMINERS
                        for it in items
                        if WORD_RE.findall(it)
                    ]
                    if len(det_flags) != 3 or len(set(det_flags)) != 1:
                        continue
                if not _triad_items_valid(items, allow_det=True):
                    continue
                seen_triad_spans.append(span)
                record(para_ok, {
                    "line": offset_to_line(line_starts, s_start),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"sentence-closing syndetic triad: '{narration[s_start : sm.end()].strip()}'",
                    "snippet": norm_text[max(0, s_start - 25) : sm.end() + 20].strip(),
                })
            for mm in TRIAD_MID_SYNDETIC_RE.finditer(narration):
                item1, m_start = _trim_triad_item1(mm.group(1).strip(), mm.start(), narration, allow_det=True)
                item3, m_end = _trim_triad_item3(mm.group(3).strip(), mm.end())
                span = (m_start, m_end)
                if spans_overlap(span, seen_triad_spans):
                    continue
                before_txt = narration[:m_start].rstrip()
                after_txt = narration[m_end:]
                if before_txt.endswith(",") or TRIAD_4PLUS_AFTER_RE.match(after_txt):
                    continue
                items = [item1, mm.group(2).strip(), item3]
                if not _triad_items_valid(items, allow_det=True):
                    continue
                # Guard against coordinate clause boundary ("He saw horses, cattle, and the men stood")
                if before_txt and before_txt[-1] not in ".!?;:":
                    after_words = WORD_RE.findall(after_txt[:25])
                    if after_words:
                        nw = after_words[0].lower()
                        if (
                            PAST_VERB_HINT_RE.fullmatch(nw)
                            or FINITE_AUX_RE.fullmatch(nw)
                            or (len(nw) >= 5 and nw.endswith("ed") and nw not in _NON_VERB_ED_WORDS)
                        ):
                            continue
                seen_triad_spans.append(span)
                record(para_ok, {
                    "line": offset_to_line(line_starts, m_start),
                    "rule": "asyndetic_triad",
                    "severity": "warn",
                    "detail": f"syndetic triad: '{narration[m_start:m_end].strip()}'",
                    "snippet": norm_text[max(0, m_start - 20) : m_end + 30].strip(),
                })

            # Sentence-level narration checks: S01 two-sent, S07, S12, S03 fragment, S17 polysyndeton, S13 timeless present
            narr_sents = split_sentences_with_offsets(narration)
            for pair_idx in range(len(narr_sents) - 1):
                s1_off, _s1_end, s1_txt = narr_sents[pair_idx]
                _s2_off, _s2_end, s2_txt = narr_sents[pair_idx + 1]
                pair_txt = f"{s1_txt} {s2_txt}"
                matched_pair = False
                cm = TWO_SENT_COPULA_RE.search(pair_txt)
                if cm:
                    subj1 = cm.group(1).lower()
                    cop1 = cm.group(2).lower()
                    neg1 = (cm.group(3) or "").lower()
                    pred2 = cm.group(6).lower()
                    has_neg = (
                        neg1 in ("not", "never")
                        or cop1.endswith("n't")
                        or subj1 in ("nobody", "no one", "none")
                    )
                    if has_neg and pred2 not in TWO_SENT_ORDINARY_PRED:
                        matched_pair = True
                        record(para_ok, {
                            "line": offset_to_line(line_starts, s1_off),
                            "rule": "not_but_two_sentence",
                            "severity": "warn",
                            "detail": "two-sentence negative-parallelism staging (copula)",
                            "snippet": pair_txt.strip()[:140],
                        })
                if not matched_pair:
                    vm = TWO_SENT_VERB_ECHO_RE.search(pair_txt)
                    if vm:
                        v1, obj1, v2, obj2 = vm.group(1), vm.group(2), vm.group(3), vm.group(4)
                        if (verb_stem_match(v1, v2) or verb_contrast_match(v1, v2)) and not (
                            v1.lower() in ITINERARY_MOTION_VERBS
                            and (ITINERARY_PLACE_RE.search(obj1) or ITINERARY_PLACE_RE.search(obj2))
                        ):
                            matched_pair = True
                            record(para_ok, {
                                "line": offset_to_line(line_starts, s1_off),
                                "rule": "not_but_two_sentence",
                                "severity": "warn",
                                "detail": f"two-sentence negative-parallelism staging (echoed verb '{v1}' -> '{v2}')",
                                "snippet": pair_txt.strip()[:140],
                            })
                if not matched_pair:
                    nm = TWO_SENT_NEG_SUBJ_RE.search(pair_txt)
                    if nm:
                        v1, obj1, v2, obj2 = nm.group(1), nm.group(2), nm.group(3), nm.group(4)
                        if (verb_stem_match(v1, v2) or verb_contrast_match(v1, v2)) and not (
                            v1.lower() in ITINERARY_MOTION_VERBS
                            and (ITINERARY_PLACE_RE.search(obj1) or ITINERARY_PLACE_RE.search(obj2))
                        ):
                            record(para_ok, {
                                "line": offset_to_line(line_starts, s1_off),
                                "rule": "not_but_two_sentence",
                                "severity": "warn",
                                "detail": f"two-sentence negative-parallelism staging (negative subject '{v1}' -> '{v2}')",
                                "snippet": pair_txt.strip()[:140],
                            })

            staccato_seq: list[tuple[int, int, bool]] = []
            prev_narr_end = 0

            for s_off, e_off, s_txt in narr_sents:
                s_words = WORD_RE.findall(s_txt)
                wcount = len(s_words)
                if wcount == 0:
                    continue
                sentence_lengths.append(wcount)

                # Break staccato runs if quoted dialogue intervened between narration sentences
                if staccato_seq and '"' in norm_text[prev_narr_end:s_off]:
                    staccato_seq.append((s_off, 99, True))
                prev_narr_end = e_off

                # Determine whether this narration slice is attached to dialogue or a ship-log/date line
                full_off, full_ctx = sentence_for_offset(full_sents, s_off, norm_text)
                is_dialogue_attached = '"' in full_ctx
                is_log_or_heading = bool(LOG_OR_HEADING_RE.search(s_txt.strip()))
                staccato_seq.append((s_off, wcount, is_dialogue_attached or is_log_or_heading))

                # S07: Participial & evaluative commentary tails
                ptail = PARTICIPLE_INTERPRETIVE_RE.search(s_txt)
                ptail_label = "sentence-ending participial tail"
                if not ptail:
                    om = PARTICIPLE_OVERLOADED_RE.search(s_txt)
                    if om:
                        tail_body = om.group(2).strip()
                        if not PARTICIPLE_PHYSICAL_SKIP_RE.match(tail_body) and PARTICIPLE_EVAL_FRAME_RE.search(tail_body):
                            ptail = om
                if not ptail:
                    ptail = PARTICIPLE_APPOSITIVE_RE.search(s_txt)
                    ptail_label = "sentence-ending evaluative appositive"
                if not ptail:
                    ptail = PARTICIPLE_ABSOLUTE_RE.search(s_txt)
                    ptail_label = "sentence-ending evaluative absolute"
                if ptail:
                    record(para_ok, {
                        "line": offset_to_line(line_starts, s_off + ptail.start()),
                        "rule": "participle_tail",
                        "severity": "warn",
                        "detail": f"{ptail_label}: '{ptail.group(0).strip()}'",
                        "snippet": s_txt[:150],
                    })

                # S17: Polysyndeton run (tight unpunctuated OR comma-separated coordinate chains)
                and_count = len(re.findall(r"\band\b", s_txt, re.IGNORECASE))
                if has_polysyndeton_chain(s_txt):
                    record(para_ok, {
                        "line": offset_to_line(line_starts, s_off),
                        "rule": "polysyndeton_run",
                        "severity": "warn",
                        "detail": f"polysyndeton run ({and_count} chained 'and's in one sentence; reserve for floods/marches)",
                        "snippet": s_txt[:150],
                    })

                # S13: Timeless-present narration review queue (non-blocking)
                if (
                    layer == "pov"
                    and wcount >= 6
                    and TIMELESS_PRESENT_RE.search(s_txt)
                    and not PAST_VERB_HINT_RE.search(s_txt)
                ):
                    timeless_queue.append({
                        "line": offset_to_line(line_starts, s_off),
                        "text": s_txt,
                    })

            # S12: Windowed staccato run detection
            # Trigger on 3 consecutive pure-narration sentences all <= 7w (with >= 2 <= 6w)
            # OR 4 consecutive pure-narration sentences with >= 3 <= 6w and max <= 12w.
            idx_s = 0
            n_seq = len(staccato_seq)
            while idx_s < n_seq:
                if idx_s + 3 <= n_seq:
                    w3 = staccato_seq[idx_s : idx_s + 3]
                    if (
                        not any(skip for _, _, skip in w3)
                        and all(wc <= 7 for _, wc, _ in w3)
                        and sum(1 for _, wc, _ in w3 if wc <= 6) >= 2
                    ):
                        run_off = w3[0][0]
                        record(para_ok, {
                            "line": offset_to_line(line_starts, run_off),
                            "rule": "staccato_run",
                            "severity": "warn",
                            "detail": "staccato run: 3 consecutive short narration sentences",
                            "snippet": norm_text[run_off : min(len(norm_text), run_off + 120)].strip(),
                        })
                        idx_s += 3
                        continue
                if idx_s + 4 <= n_seq:
                    w4 = staccato_seq[idx_s : idx_s + 4]
                    if (
                        not any(skip for _, _, skip in w4)
                        and sum(1 for _, wc, _ in w4 if wc <= 6) >= 3
                        and max(wc for _, wc, _ in w4) <= 12
                    ):
                        run_off = w4[0][0]
                        record(para_ok, {
                            "line": offset_to_line(line_starts, run_off),
                            "rule": "staccato_run",
                            "severity": "warn",
                            "detail": "staccato run: 3 of 4 consecutive narration sentences <= 6 words",
                            "snippet": norm_text[run_off : min(len(norm_text), run_off + 120)].strip(),
                        })
                        idx_s += 4
                        continue
                idx_s += 1

            # S03: Dramatic fragments (standalone, opening/closing, mid-paragraph punchline, or post-dialogue)
            pure_frag_sents: list[tuple[int, int, str, bool]] = []
            for fs_off, fs_end, fs_txt in full_sents:
                if '"' in fs_txt:
                    continue
                if narration[fs_off:fs_end].strip() != fs_txt.strip():
                    continue
                fw = len(WORD_RE.findall(fs_txt))
                if fw == 0:
                    continue
                pure_frag_sents.append((fs_off, fw, fs_txt, is_verbless_fragment(fs_txt, fw, max_words=7)))

            if pure_frag_sents:
                if len(pure_frag_sents) >= 2 and len(pure_frag_sents) == len(full_sents) and all(
                    is_frag for _, _, _, is_frag in pure_frag_sents
                ):
                    s_off = pure_frag_sents[0][0]
                    record(para_ok, {
                        "line": offset_to_line(line_starts, s_off),
                        "rule": "standalone_fragment",
                        "severity": "warn",
                        "detail": f"multi-fragment paragraph ({len(pure_frag_sents)} verbless fragments)",
                        "snippet": norm_text[:140],
                    })
                else:
                    idx_f = 0
                    n_f = len(pure_frag_sents)
                    while idx_f < n_f:
                        s_off, wcount, s_txt, is_frag = pure_frag_sents[idx_f]
                        if not is_frag:
                            idx_f += 1
                            continue
                        run_end = idx_f + 1
                        while run_end < n_f and pure_frag_sents[run_end][3]:
                            run_end += 1
                        if run_end - idx_f >= 2:
                            record(para_ok, {
                                "line": offset_to_line(line_starts, s_off),
                                "rule": "standalone_fragment",
                                "severity": "warn",
                                "detail": f"consecutive verbless dramatic fragments ({run_end - idx_f} fragments)",
                                "snippet": norm_text[s_off : min(len(norm_text), s_off + 120)].strip(),
                            })
                        else:
                            label = (
                                f"standalone dramatic fragment ({wcount} words)"
                                if len(full_sents) == 1
                                else f"verbless dramatic fragment ({wcount} words)"
                            )
                            record(para_ok, {
                                "line": offset_to_line(line_starts, s_off),
                                "rule": "standalone_fragment",
                                "severity": "warn",
                                "detail": label,
                                "snippet": s_txt,
                            })
                        idx_f = run_end

        # S20: Scene closing-lines table & callback overlap
        if scene_paras:
            last_para = scene_paras[-1]
            last_sents = split_sentences_with_offsets(normalize_quotes(last_para["text"]))
            closing_line = last_sents[-1][2] if last_sents else last_para["text"][:120]
            closing_line_no = offset_to_line(
                last_para["line_starts"], last_sents[-1][0] if last_sents else 0
            )
            overlap: list[str] = []
            if len(scene_paras) >= 2:
                opening_paras = scene_paras[:2] if len(scene_paras) >= 3 else scene_paras[:1]
                first_cw: set[str] = set()
                for op in opening_paras:
                    first_cw |= content_words(op["text"])
                last_cw = content_words(last_para["text"])
                overlap = sorted(w for w in (first_cw & last_cw) if len(w) >= 4)[:8]
            closing_table.append({
                "scene": scene["title"],
                "words": scene_words,
                "closing_line_no": closing_line_no,
                "closing_sentence": closing_line,
                "callback_overlap": overlap,
            })

    total_words = len(all_words)
    per_1k = 1000.0 / total_words if total_words else 0.0
    triads_per_1k = round(triad_count * per_1k, 2)
    abstract_pct = round((len(abstract_nouns) / total_words) * 100.0, 2) if total_words else 0.0

    if triad_count >= 2 and triads_per_1k > 4.5:
        findings.append({
            "line": 1,
            "rule": "triad_density",
            "severity": "warn",
            "detail": f"high triad density: {triads_per_1k}/1k words ({triad_count} total; target <= 4.5/1k)",
            "snippet": "",
        })
    if total_words >= 150 and abstract_pct > 2.5:
        findings.append({
            "line": 1,
            "rule": "abstract_noun_share",
            "severity": "warn",
            "detail": f"high abstract noun share (concrete terms excluded): {abstract_pct}% ({len(abstract_nouns)} words; target <= 2.5%)",
            "snippet": "",
        })

    if len(sentence_lengths) >= 2:
        mean_len = round(statistics.mean(sentence_lengths), 1)
        stdev_len = round(statistics.stdev(sentence_lengths), 1)
    elif sentence_lengths:
        mean_len = float(sentence_lengths[0])
        stdev_len = 0.0
    else:
        mean_len = stdev_len = 0.0

    return {
        "file": str(path),
        "metrics": {
            "words": total_words,
            "paragraphs": total_paragraphs,
            "narration_sentences": len(sentence_lengths),
            "sentence_len_mean": mean_len,
            "sentence_len_stdev": stdev_len,
            "em_dash_narrative": em_dash_narrative,
            "em_dash_dialogue_cut": em_dash_dialogue_cut,
            "other_dash_narrative": other_dash_narrative,
            "semicolons_per_1k": round(semicolons * per_1k, 2),
            "colons_per_1k": round(colons * per_1k, 2),
            "triads_total": triad_count,
            "triads_per_1k": triads_per_1k,
            "abstract_nouns_count": len(abstract_nouns),
            "abstract_nouns_pct": abstract_pct,
            "suppressions_count": len(suppressions),
            "timeless_present_review": len(timeless_queue),
        },
        "findings": sorted(findings, key=lambda f: (f["line"], f["rule"])),
        "suppressions": suppressions,
        "timeless_present_queue": timeless_queue,
        "closing_table": closing_table,
    }


def print_report(results: list[dict[str, Any]]) -> tuple[int, int]:
    total_errors = 0
    total_warns = 0
    for res in results:
        m = res["metrics"]
        print(f"=== {res['file']} ===")
        print(
            f"  Words: {m['words']} | Paras: {m['paragraphs']} | Narr. sents: {m['narration_sentences']} "
            f"(mean {m['sentence_len_mean']}w, stdev {m['sentence_len_stdev']}w)"
        )
        print(
            f"  Dashes (narr): {m['em_dash_narrative']} em, {m['other_dash_narrative']} other "
            f"(dialogue cuts: {m['em_dash_dialogue_cut']}) | "
            f"Semicolons: {m['semicolons_per_1k']}/1k | Colons: {m['colons_per_1k']}/1k | "
            f"Triads: {m['triads_total']} ({m['triads_per_1k']}/1k) | "
            f"Abstract nouns: {m['abstract_nouns_count']} ({m['abstract_nouns_pct']}%) | "
            f"Suppressions: {m['suppressions_count']}"
        )
        blocking_or_warn = [f for f in res["findings"] if f["severity"] in ("error", "warn")]
        infos = [f for f in res["findings"] if f["severity"] == "info"]
        if not blocking_or_warn:
            print("  Findings: 0 errors, 0 warnings (Stage 1 clean)")
        else:
            for f in blocking_or_warn:
                tag = f["severity"].upper()
                if f["severity"] == "error":
                    total_errors += 1
                else:
                    total_warns += 1
                print(f"  [{tag}] L{f['line']} ({f['rule']}): {f['detail']}")
                if f["snippet"]:
                    print(f"      > {f['snippet']}")
        if res["suppressions"]:
            print(f"  Inline suppressions ({len(res['suppressions'])}):")
            for sup in res["suppressions"]:
                print(f'      L{sup["line"]} ({sup["rule"]}): "{sup["reason"]}"')
        if infos:
            print("  Notes (for Stage 2 review):")
            for f in infos:
                print(f"  [INFO] L{f['line']} ({f['rule']}): {f['detail']}")
                if f["snippet"]:
                    print(f"      > {f['snippet']}")
        if res["timeless_present_queue"]:
            print("  Timeless-present narration sentences (verify character thinking vs. narrator verdict):")
            for item in res["timeless_present_queue"]:
                print(f"      L{item['line']}: {item['text']}")
        if res["closing_table"]:
            print("  Scene closing lines & callback check:")
            for row in res["closing_table"]:
                cb = f" [CALLBACK overlap: {', '.join(row['callback_overlap'])}]" if row["callback_overlap"] else ""
                print(f"      {row['scene']} ({row['words']}w) -> L{row['closing_line_no']}: {row['closing_sentence']}{cb}")
        print()
    return total_errors, total_warns


def main() -> int:
    parser = argparse.ArgumentParser(description="Layer-aware mechanical prose linter for Pacifica drafts.")
    parser.add_argument("files", nargs="+", type=Path, help="Markdown prose file(s) to check.")
    parser.add_argument("--layer", choices=["pov", "chronicler", "document"], default="pov", help="Default layer.")
    parser.add_argument("--year", type=int, default=None, help="Default scene year for dated-vocabulary checks.")
    parser.add_argument("--subtext", action="append", default=[], help="Subtext line to check for leaks.")
    parser.add_argument("--json", action="store_true", help="Output JSON report.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors.")
    args = parser.parse_args()

    rules = load_rules()
    results = [
        analyze_file(p, rules, default_layer=args.layer, default_year=args.year, cli_subtexts=args.subtext)
        for p in args.files
    ]
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        errors = sum(1 for r in results for f in r["findings"] if f["severity"] == "error")
        warns = sum(1 for r in results for f in r["findings"] if f["severity"] == "warn")
    else:
        errors, warns = print_report(results)

    if errors > 0 or (args.strict and warns > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
