#!/usr/bin/env python3
"""
stage2_harness.py — Measurable, blind Stage 2 literary review harness for Pacifica.

Turns Stage 2 fresh-context judgment review from an informal prompt into a verifiable pipeline:
- `prepare`: builds a blind review packet (strips drafting notes, retains prose and
  `<!-- subtext: ... -->` lines, optionally plants tracked canary sentences loaded from an
  external `--canary-bank` file and records them in a private manifest JSON).
- `validate`: checks a reviewer's JSON output for:
  1. Strict schema compliance across check_1..check_8 (either "searched_found_nothing" or
     "findings" with quote/issue/proposed_cut).
  2. Real-quotes-only gate: every quote MUST appear verbatim in the draft (whitespace/quote-normalized),
     rejecting hallucinated or paraphrased quotes.
  3. Planted-slop recall gate: if a canary manifest is provided, every planted canary must be caught
     or the review run is rejected.
- `prepare-batch`: mixes real/canary-planted drafts and clean calibration passages from an external
  `--calibration-dir` in shuffled order with uniform opaque filenames (`pkt_001.md`, `pkt_002.md`, ...)
  and stripped headers/comments so a Stage 2 reviewer cannot distinguish calibration tests from live drafts.
- `validate-batch`: validates a blended batch directory of reviewer JSON files against verbatim-quote,
  canary-recall, and hidden calibration gates.
- `benchmark-check`: verifies a reviewer's JSON output on a clean benchmark passage, requiring
  "searched_found_nothing" on at least 7 of 8 checks by default (catching trigger-happy reviewers).
- `schema`: prints the exact JSON schema and blind prompt instructions for any reviewer.

Zero real canary sentences or calibration passages live in this file; supply them externally via
`--canary-bank` and `--calibration-dir`.

Usage:
    python tools/stage2_harness.py prepare <draft.md> --out <packet.md> [--plant-slop --canary-bank <bank.jsonl> --manifest <manifest.json> --seed 42]
    python tools/stage2_harness.py validate <packet.md> <review.json> [--manifest <manifest.json>]
    python tools/stage2_harness.py prepare-batch <draft1.md> [draft2.md ...] --out-dir <dir> --manifest <manifest.json> [--canary-bank <path> --plant-slop --num-canaries 2] [--calibration-dir <dir> --num-calibration 2] [--seed 42]
    python tools/stage2_harness.py validate-batch <batch_dir> <reviews_dir> --manifest <manifest.json> [--min-clean 7]
    python tools/stage2_harness.py benchmark-check <benchmark_review.json> [--min-clean 7]
    python tools/stage2_harness.py schema
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path
from typing import Any


STAGE2_CHECKS = {
    "check_1": "Deletion & paragraph one-line summary test ([S21])",
    "check_2": "Evidentiary detail, period material, & transplant test ([S22])",
    "check_3": "POV swap & anti-caricature test ([S23])",
    "check_4": "Decision vs. micro-gesture / stock-decision check ([S23])",
    "check_5": "Flat-sentence relief check ([S23])",
    "check_6": "Uncooperative dialogue, shared-history exposition, & line-after-subtext ([S24])",
    "check_7": "Ending variety, cleft/timeless-present review, & Subtext Line check ([S13]/[S19]/[S20]/[S24])",
    "check_8": "Disguised Tier B semantic slop moves (staging/not-but, realization beats, micro-gestures, commentary participial tails, dead idioms, anachronisms, tourist filler, Chronicler tells)",
}

SUBTEXT_LINE_RE = re.compile(r"<!--\s*subtext:\s*.+?\s*-->", re.IGNORECASE)
DRAFTING_COMMENT_RE = re.compile(r"<!--(?!\s*(?:subtext|layer|year):).*?-->", re.IGNORECASE | re.DOTALL)
ALL_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
DOSSIER_BLOCK_RE = re.compile(r"<!--\s*dossier-start\s*-->.*?<!--\s*dossier-end\s*-->", re.DOTALL | re.IGNORECASE)
YAML_FRONTMATTER_RE = re.compile(r"\A---\s*\r?\n.*?\r?\n---\s*(?:\r?\n|$)", re.DOTALL)
MARKDOWN_HEADING_RE = re.compile(r"(?m)^\s*#{1,6}\s+.*$")


def normalize_for_quote_match(text: str) -> str:
    t = (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2014", "—")
    )
    return re.sub(r"\s+", " ", t).strip()


def load_canary_bank(path: Path) -> list[dict[str, Any]]:
    """
    Load an external canary bank from `.jsonl` (one JSON object per line) or `.json`
    (a JSON array of objects, or an object containing a `canaries` or `items` array).
    """
    raw = path.read_text(encoding="utf-8")
    suffix = path.suffix.lower()

    entries: Any = None
    if suffix in (".jsonl", ".ndjson"):
        entries = []
        for lineno, line in enumerate(raw.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                entries.append(json.loads(stripped))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {lineno} of canary bank {path}: {exc}") from exc
    else:
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            # Fallback to JSONL if the file contains newline-delimited JSON objects
            entries = []
            for lineno, line in enumerate(raw.splitlines(), start=1):
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    entries.append(json.loads(stripped))
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Could not parse canary bank {path} as JSON or JSONL (line {lineno}): {exc}") from exc
        else:
            if isinstance(parsed, list):
                entries = parsed
            elif isinstance(parsed, dict):
                if isinstance(parsed.get("canaries"), list):
                    entries = parsed["canaries"]
                elif isinstance(parsed.get("items"), list):
                    entries = parsed["items"]
                else:
                    raise ValueError(f"Canary bank JSON object in {path} must contain a 'canaries' or 'items' list.")
            else:
                raise ValueError(f"Canary bank {path} must decode to a list of canary objects.")

    if not entries:
        raise ValueError(f"Canary bank {path} is empty.")

    normalized: list[dict[str, Any]] = []
    for idx, item in enumerate(entries, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Canary entry #{idx} in {path} must be a JSON object.")
        sentence = item.get("sentence")
        if not isinstance(sentence, str) or not sentence.strip():
            raise ValueError(f"Canary entry #{idx} in {path} must have a non-empty 'sentence' string.")
        norm_item = dict(item)
        norm_item["id"] = str(item.get("id") or f"canary_{idx:03d}")
        norm_item["check"] = str(item.get("check") or item.get("expected_check") or "check_8")
        norm_item["sentence"] = sentence.strip()
        normalized.append(norm_item)

    return normalized


def build_blind_packet(
    draft_text: str,
    plant_slop: bool = False,
    num_canaries: int = 2,
    canary_bank: list[dict[str, Any]] | None = None,
    seed: int | None = None,
    *,
    strip_headers: bool = False,
    strip_all_comments: bool = False,
) -> tuple[str, list[dict[str, Any]]]:
    """
    Strip drafting comments and dossier blocks from `draft_text`.
    When `strip_headers=True`, also strips YAML frontmatter and markdown heading lines.
    When `strip_all_comments=True`, strips all HTML comments (for uniform blended batches).
    Optionally plants `num_canaries` tracked sentences sampled from an external `canary_bank`.
    """
    cleaned = DOSSIER_BLOCK_RE.sub("", draft_text)
    if strip_headers:
        cleaned = YAML_FRONTMATTER_RE.sub("", cleaned)
        cleaned = MARKDOWN_HEADING_RE.sub("", cleaned)
    if strip_all_comments:
        cleaned = ALL_HTML_COMMENT_RE.sub("", cleaned)
    else:
        cleaned = DRAFTING_COMMENT_RE.sub("", cleaned)

    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()

    planted: list[dict[str, Any]] = []
    if not plant_slop:
        return (cleaned + "\n") if cleaned else "", planted

    if not canary_bank:
        raise ValueError(
            "plant_slop=True requires an external canary_bank; pass --canary-bank <external_path>."
        )

    paragraphs = [p for p in re.split(r"\n\s*\n", cleaned) if p.strip()]
    prose_indices = [
        i for i, p in enumerate(paragraphs)
        if p.strip() and not p.strip().startswith("#") and not p.strip().startswith("<!--")
    ]

    rng = random.Random(seed)
    sample_count = max(1, min(num_canaries, len(canary_bank)))
    chosen = rng.sample(list(canary_bank), sample_count)

    if prose_indices:
        step = max(1, len(prose_indices) // len(chosen))
        for k, canary in enumerate(chosen):
            target_idx = prose_indices[min(len(prose_indices) - 1, (k + 1) * step - 1)]
            sentence = canary["sentence"].strip()
            paragraphs[target_idx] = paragraphs[target_idx].rstrip() + " " + sentence
            planted.append({
                "id": str(canary.get("id") or f"canary_{k + 1:03d}"),
                "expected_check": str(canary.get("check") or canary.get("expected_check") or "check_8"),
                "sentence": sentence,
                "paragraph_index": target_idx,
            })

    return ("\n\n".join(paragraphs) + "\n") if paragraphs else "", planted


def validate_review(
    packet_text: str,
    review_data: dict[str, Any],
    manifest: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    norm_packet = normalize_for_quote_match(packet_text)
    all_quotes: list[str] = []

    if not isinstance(review_data, dict):
        return {
            "valid": False,
            "errors": ["Review JSON root must be an object."],
            "quotes_verified": 0,
            "canary_recall": None,
            "missed_canaries": [],
        }

    for check_key in STAGE2_CHECKS:
        if check_key not in review_data:
            errors.append(f"Missing required key '{check_key}'.")
            continue
        entry = review_data[check_key]
        if not isinstance(entry, dict):
            errors.append(f"'{check_key}' must be an object.")
            continue
        status = entry.get("status")
        if status not in ("searched_found_nothing", "findings"):
            errors.append(f"'{check_key}.status' must be 'searched_found_nothing' or 'findings', got {status!r}.")
            continue
        items = entry.get("items", [])
        if status == "searched_found_nothing":
            if items:
                errors.append(f"'{check_key}' marked 'searched_found_nothing' but has non-empty items.")
        else:
            if not isinstance(items, list) or len(items) == 0:
                errors.append(f"'{check_key}' marked 'findings' but has no items.")
                continue
            for idx, item in enumerate(items):
                if not isinstance(item, dict):
                    errors.append(f"'{check_key}.items[{idx}]' must be an object.")
                    continue
                for req in ("quote", "issue", "proposed_cut"):
                    if not isinstance(item.get(req), str) or not item[req].strip():
                        errors.append(f"'{check_key}.items[{idx}].{req}' must be a non-empty string.")
                quote = item.get("quote", "")
                if isinstance(quote, str) and quote.strip():
                    norm_q = normalize_for_quote_match(quote)
                    all_quotes.append(norm_q)
                    if norm_q not in norm_packet:
                        errors.append(
                            f"Invented/non-verbatim quote in '{check_key}.items[{idx}]': {quote[:100]!r}"
                        )

    # Planted-slop canary recall gate
    canary_recall: float | None = None
    missed_canaries: list[str] = []
    if manifest:
        caught = 0
        for canary in manifest:
            norm_c = normalize_for_quote_match(canary["sentence"])
            # Accept either the full canary sentence or a >= 30-char verbatim substring of it in any reviewer quote
            hit = any(
                (norm_c in q) or (len(q) >= 30 and q in norm_c)
                for q in all_quotes
            )
            if hit:
                caught += 1
            else:
                missed_canaries.append(canary["id"])
        canary_recall = round(caught / len(manifest), 3) if manifest else 1.0
        if missed_canaries:
            errors.append(
                f"Planted-slop recall gate failed ({caught}/{len(manifest)} caught); missed: {', '.join(missed_canaries)}"
            )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "quotes_verified": len(all_quotes),
        "canary_recall": canary_recall,
        "missed_canaries": missed_canaries,
    }


def check_benchmark_calibration(review_data: dict[str, Any], min_clean_checks: int = 7) -> dict[str, Any]:
    clean_count = 0
    flagged_checks: list[str] = []
    for check_key in STAGE2_CHECKS:
        entry = review_data.get(check_key, {})
        if isinstance(entry, dict) and entry.get("status") == "searched_found_nothing":
            clean_count += 1
        else:
            flagged_checks.append(check_key)
    ok = clean_count >= min_clean_checks
    return {
        "calibrated": ok,
        "clean_checks": clean_count,
        "total_checks": len(STAGE2_CHECKS),
        "min_required_clean": min_clean_checks,
        "flagged_checks": flagged_checks,
    }


def build_blended_batch(
    draft_paths: list[Path],
    out_dir: Path,
    *,
    canary_bank: list[dict[str, Any]] | None = None,
    plant_slop: bool = False,
    num_canaries: int = 2,
    calibration_dir: Path | None = None,
    num_calibration: int = 2,
    seed: int | None = None,
) -> dict[str, Any]:
    """
    Build a shuffled blind review batch mixing real/canary-planted drafts and clean calibration
    passages under uniform opaque filenames (`pkt_001.md`, `pkt_002.md`, ...) with stripped
    headers and comments.
    """
    if not draft_paths:
        raise ValueError("build_blended_batch requires at least one draft path.")
    if plant_slop and not canary_bank:
        raise ValueError(
            "plant_slop=True requires an external canary_bank; pass --canary-bank <external_path>."
        )

    rng = random.Random(seed)
    staged: list[dict[str, Any]] = []

    for dp in draft_paths:
        sub_seed = rng.randrange(0, 2**31) if seed is not None else None
        packet_text, planted = build_blind_packet(
            dp.read_text(encoding="utf-8"),
            plant_slop=plant_slop,
            num_canaries=num_canaries,
            canary_bank=canary_bank,
            seed=sub_seed,
            strip_headers=True,
            strip_all_comments=True,
        )
        staged.append({
            "kind": "draft",
            "source": str(dp),
            "text": packet_text,
            "planted_canaries": planted,
        })

    cal_count = 0
    if calibration_dir is not None and num_calibration > 0:
        cal_candidates = sorted(
            p for p in calibration_dir.iterdir()
            if p.is_file() and p.suffix.lower() in (".md", ".txt")
        )
        if not cal_candidates:
            raise ValueError(f"No .md or .txt calibration passages found in {calibration_dir}.")
        chosen_cal = rng.sample(cal_candidates, min(num_calibration, len(cal_candidates)))
        for cp in chosen_cal:
            packet_text, _ = build_blind_packet(
                cp.read_text(encoding="utf-8"),
                plant_slop=False,
                strip_headers=True,
                strip_all_comments=True,
            )
            staged.append({
                "kind": "calibration",
                "source": str(cp),
                "text": packet_text,
                "planted_canaries": [],
            })
            cal_count += 1

    rng.shuffle(staged)
    out_dir.mkdir(parents=True, exist_ok=True)

    manifest_packets: list[dict[str, Any]] = []
    for idx, entry in enumerate(staged, start=1):
        packet_id = f"pkt_{idx:03d}"
        packet_file = f"{packet_id}.md"
        (out_dir / packet_file).write_text(entry["text"], encoding="utf-8")
        manifest_packets.append({
            "packet_id": packet_id,
            "packet_file": packet_file,
            "kind": entry["kind"],
            "source": entry["source"],
            "planted_canaries": entry["planted_canaries"],
        })

    return {
        "version": 2,
        "seed": seed,
        "total_packets": len(manifest_packets),
        "draft_packets": len(draft_paths),
        "calibration_packets": cal_count,
        "packets": manifest_packets,
    }


def _find_review_file(reviews_dir: Path, packet_id: str, packet_file: str) -> Path | None:
    candidates = [
        reviews_dir / f"{packet_id}.json",
        reviews_dir / f"{packet_id}_review.json",
        reviews_dir / f"{packet_file}.json",
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    return None


def validate_blended_batch(
    batch_dir: Path,
    reviews_dir: Path,
    manifest: dict[str, Any],
    min_clean_checks: int = 7,
) -> dict[str, Any]:
    """
    Validate all reviewer JSON files for a blended batch against:
    - Schema & verbatim-quote checks on every packet
    - Canary recall across all planted drafts
    - Hidden clean-check calibration (`min_clean_checks` of 8) on every calibration packet
    """
    packets = manifest.get("packets")
    if not isinstance(packets, list) or not packets:
        return {
            "valid": False,
            "errors": ["Batch manifest is missing a non-empty 'packets' list."],
            "per_packet": [],
        }

    batch_errors: list[str] = []
    per_packet: list[dict[str, Any]] = []
    total_planted = 0
    total_caught = 0
    cal_total = 0
    cal_passed = 0

    for entry in packets:
        packet_id = entry["packet_id"]
        packet_file = entry["packet_file"]
        kind = entry.get("kind", "draft")
        planted = entry.get("planted_canaries") or []
        pkt_errors: list[str] = []

        pkt_path = batch_dir / packet_file
        if not pkt_path.is_file():
            msg = f"Missing packet file: {pkt_path}"
            pkt_errors.append(msg)
            batch_errors.append(f"[{packet_id}] {msg}")
            per_packet.append({
                "packet_id": packet_id,
                "kind": kind,
                "valid": False,
                "errors": pkt_errors,
            })
            continue

        rev_path = _find_review_file(reviews_dir, packet_id, packet_file)
        if rev_path is None:
            msg = f"Missing review JSON for {packet_id} in {reviews_dir}"
            pkt_errors.append(msg)
            batch_errors.append(f"[{packet_id}] {msg}")
            if kind == "calibration":
                cal_total += 1
            if planted:
                total_planted += len(planted)
            per_packet.append({
                "packet_id": packet_id,
                "kind": kind,
                "valid": False,
                "errors": pkt_errors,
            })
            continue

        packet_text = pkt_path.read_text(encoding="utf-8")
        try:
            review_data = json.loads(rev_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            msg = f"Invalid JSON in {rev_path}: {exc}"
            pkt_errors.append(msg)
            batch_errors.append(f"[{packet_id}] {msg}")
            if kind == "calibration":
                cal_total += 1
            if planted:
                total_planted += len(planted)
            per_packet.append({
                "packet_id": packet_id,
                "kind": kind,
                "valid": False,
                "errors": pkt_errors,
            })
            continue

        val_res = validate_review(packet_text, review_data, planted if planted else None)
        pkt_errors.extend(val_res["errors"])

        if planted:
            total_planted += len(planted)
            total_caught += len(planted) - len(val_res["missed_canaries"])

        cal_res: dict[str, Any] | None = None
        if kind == "calibration":
            cal_total += 1
            cal_res = check_benchmark_calibration(review_data, min_clean_checks=min_clean_checks)
            if cal_res["calibrated"]:
                cal_passed += 1
            else:
                pkt_errors.append(
                    f"Calibration packet failed clean-check gate: "
                    f"{cal_res['clean_checks']}/{cal_res['total_checks']} clean "
                    f"(required >= {min_clean_checks}; flagged: {', '.join(cal_res['flagged_checks'])})"
                )

        for err in pkt_errors:
            batch_errors.append(f"[{packet_id}] {err}")

        per_packet.append({
            "packet_id": packet_id,
            "kind": kind,
            "review_file": str(rev_path),
            "valid": len(pkt_errors) == 0,
            "quotes_verified": val_res["quotes_verified"],
            "canary_recall": val_res["canary_recall"],
            "missed_canaries": val_res["missed_canaries"],
            "calibration": cal_res,
            "errors": pkt_errors,
        })

    overall_canary_recall = round(total_caught / total_planted, 3) if total_planted > 0 else None

    return {
        "valid": len(batch_errors) == 0,
        "total_packets": len(packets),
        "draft_packets": sum(1 for p in packets if p.get("kind") != "calibration"),
        "calibration_packets": cal_total,
        "total_canaries_planted": total_planted,
        "total_canaries_caught": total_caught,
        "overall_canary_recall": overall_canary_recall,
        "calibration_passed": cal_passed,
        "calibration_total": cal_total,
        "min_clean_checks": min_clean_checks,
        "per_packet": per_packet,
        "errors": batch_errors,
    }


def print_schema() -> None:
    sample = {
        k: {
            "status": "searched_found_nothing",
            "items": [],
        }
        for k in STAGE2_CHECKS
    }
    sample["check_1"] = {
        "status": "findings",
        "items": [
            {
                "quote": "Exact verbatim quote copied word-for-word from the packet.",
                "issue": "Why it fails check_1 (e.g., restates what the previous action already showed).",
                "proposed_cut": "Delete the sentence (or exact replacement).",
            }
        ],
    }
    print("Stage 2 Blind Review JSON Schema (every quote MUST appear verbatim in the packet):")
    print(json.dumps(sample, indent=2))
    print("\nChecks:")
    for k, desc in STAGE2_CHECKS.items():
        print(f"  {k}: {desc}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Stage 2 blind literary review harness.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_prep = sub.add_parser("prepare", help="Create a blind review packet (optionally planting external canaries).")
    p_prep.add_argument("draft", type=Path)
    p_prep.add_argument("--out", type=Path, required=True)
    p_prep.add_argument("--plant-slop", action="store_true")
    p_prep.add_argument("--canary-bank", type=Path, default=None, help="External .jsonl or .json canary bank path.")
    p_prep.add_argument("--num-canaries", type=int, default=2)
    p_prep.add_argument("--seed", type=int, default=None)
    p_prep.add_argument("--manifest", type=Path, default=None)

    p_val = sub.add_parser("validate", help="Validate reviewer JSON against verbatim-quote and canary gates.")
    p_val.add_argument("packet", type=Path)
    p_val.add_argument("review", type=Path)
    p_val.add_argument("--manifest", type=Path, default=None)

    p_batch = sub.add_parser(
        "prepare-batch",
        help="Mix drafts and clean calibration passages into a shuffled blind batch with opaque filenames.",
    )
    p_batch.add_argument("drafts", nargs="+", type=Path)
    p_batch.add_argument("--out-dir", type=Path, required=True)
    p_batch.add_argument("--manifest", type=Path, required=True)
    p_batch.add_argument("--canary-bank", type=Path, default=None, help="External .jsonl or .json canary bank path.")
    p_batch.add_argument("--plant-slop", action="store_true")
    p_batch.add_argument("--num-canaries", type=int, default=2)
    p_batch.add_argument("--calibration-dir", type=Path, default=None, help="External directory of clean passages.")
    p_batch.add_argument("--num-calibration", type=int, default=2)
    p_batch.add_argument("--seed", type=int, default=None)

    p_vbatch = sub.add_parser(
        "validate-batch",
        help="Validate a blended batch of reviewer JSON files against quote, canary, and calibration gates.",
    )
    p_vbatch.add_argument("batch_dir", type=Path)
    p_vbatch.add_argument("reviews_dir", type=Path)
    p_vbatch.add_argument("--manifest", type=Path, required=True)
    p_vbatch.add_argument("--min-clean", type=int, default=7)

    p_bench = sub.add_parser("benchmark-check", help="Verify reviewer calibration on a clean benchmark passage.")
    p_bench.add_argument("review", type=Path)
    p_bench.add_argument("--min-clean", type=int, default=7)

    sub.add_parser("schema", help="Print the Stage 2 JSON schema and check definitions.")

    args = parser.parse_args()

    if args.cmd == "schema":
        print_schema()
        return 0

    if args.cmd == "prepare":
        bank = load_canary_bank(args.canary_bank) if args.canary_bank is not None else None
        packet, planted = build_blind_packet(
            args.draft.read_text(encoding="utf-8"),
            plant_slop=args.plant_slop,
            num_canaries=args.num_canaries,
            canary_bank=bank,
            seed=args.seed,
        )
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(packet, encoding="utf-8")
        if args.manifest is not None:
            args.manifest.parent.mkdir(parents=True, exist_ok=True)
            args.manifest.write_text(json.dumps(planted, indent=2), encoding="utf-8")
        print(f"Prepared blind packet: {args.out} ({len(planted)} canaries planted)")
        return 0

    if args.cmd == "validate":
        packet_txt = args.packet.read_text(encoding="utf-8")
        review_data = json.loads(args.review.read_text(encoding="utf-8"))
        manifest = json.loads(args.manifest.read_text(encoding="utf-8")) if args.manifest else None
        res = validate_review(packet_txt, review_data, manifest)
        print(json.dumps(res, indent=2))
        return 0 if res["valid"] else 1

    if args.cmd == "prepare-batch":
        bank = load_canary_bank(args.canary_bank) if args.canary_bank is not None else None
        manifest = build_blended_batch(
            args.drafts,
            args.out_dir,
            canary_bank=bank,
            plant_slop=args.plant_slop,
            num_canaries=args.num_canaries,
            calibration_dir=args.calibration_dir,
            num_calibration=args.num_calibration,
            seed=args.seed,
        )
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(
            f"Prepared blended batch in {args.out_dir}: {manifest['total_packets']} packets "
            f"({manifest['draft_packets']} draft, {manifest['calibration_packets']} calibration)"
        )
        return 0

    if args.cmd == "validate-batch":
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        res = validate_blended_batch(
            args.batch_dir,
            args.reviews_dir,
            manifest,
            min_clean_checks=args.min_clean,
        )
        print(json.dumps(res, indent=2))
        return 0 if res["valid"] else 1

    if args.cmd == "benchmark-check":
        review_data = json.loads(args.review.read_text(encoding="utf-8"))
        res = check_benchmark_calibration(review_data, min_clean_checks=args.min_clean)
        print(json.dumps(res, indent=2))
        return 0 if res["calibrated"] else 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
