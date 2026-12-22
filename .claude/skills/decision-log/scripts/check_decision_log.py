#!/usr/bin/env python3
# version: 1.1.0 | updated: 2026-12-17
"""Read-only checker for decision logs in the decision-log skill's TSV format.

Usage:
    python .claude/skills/decision-log/scripts/check_decision_log.py <log.tsv>
        [--current] [--open] [--config PATH]

Exit codes: 0 no errors (warnings allowed), 1 errors found,
2 file unreadable, bad arguments or bad config, 3 log not in decision-log format
(header lacks one of ALL_COLUMNS; convert it first). Never modifies any file.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ALL_COLUMNS: list[str] = [
    "id",
    "date",
    "area",
    "decision",
    "reason",
    "cost_if_wrong",
    "decided_by",
    "status",
    "supersedes",
    "related",
    "notes_editable",
    "source",
]
REQUIRED_COLUMNS: list[str] = ["id", "date", "area", "decision", "reason", "decided_by", "status"]
STATUSES: tuple[str, ...] = ("open", "proposed", "decided", "superseded", "withdrawn")
DEFAULT_DECIDED_BY: tuple[str, ...] = ("human", "agent-accepted", "agent")
LONG_DECISION_CHARS = 600
CONFIG_RELATIVE = Path(".claude") / "decision-log.json"

ID_RE = re.compile(r"^D\d+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class LogReadError(Exception):
    """The log or config could not be read at all."""


@dataclass
class Finding:
    level: str  # "ERROR" or "WARNING"
    line: int | None
    id: str | None
    message: str

    def __str__(self) -> str:
        parts = [self.level]
        if self.line is not None:
            parts.append(f"line {self.line}")
        if self.id:
            parts.append(f"({self.id})")
        return " ".join(parts) + f": {self.message}"


@dataclass
class Row:
    line: int
    cells: dict[str, str]


@dataclass
class Log:
    path: Path
    header: list[str]
    rows: list[Row]
    findings: list[Finding]


def load_log(path: Path) -> Log:
    path = Path(path)
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise LogReadError(f"{path}: cannot read file ({exc.strerror or exc})") from exc

    findings: list[Finding] = []
    has_bom = data.startswith(b"\xef\xbb\xbf")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise LogReadError(
            f"{path}: not valid UTF-8 (byte {exc.start}). If it was saved from Excel as "
            "'Text (Tab delimited)', re-save it as UTF-8."
        ) from exc
    if has_bom:
        findings.append(Finding("WARNING", 1, None, "file starts with a BOM (typical of a spreadsheet save)"))

    crlf = text.count("\r\n")
    lf_only = text.count("\n") - crlf
    if crlf and lf_only:
        findings.append(Finding("WARNING", None, None, f"mixed line endings ({crlf} CRLF, {lf_only} LF)"))

    # Split on line breaks only: str.splitlines() would also split on characters such as
    # U+2028 that text pasted from Word or the web can carry inside a cell.
    lines = re.split(r"\r?\n", text)
    if lines and lines[-1] == "":
        lines.pop()
    if not lines:
        findings.append(Finding("ERROR", 1, None, "file is empty (no header row)"))
        return Log(path, [], [], findings)

    header = [h.strip() for h in lines[0].split("\t")]
    seen: set[str] = set()
    for name in header:
        if name in seen:
            findings.append(Finding("ERROR", 1, None, f"duplicate column '{name}'"))
        seen.add(name)
    for name in REQUIRED_COLUMNS:
        if name not in seen:
            findings.append(Finding("ERROR", 1, None, f"required column '{name}' is missing"))

    id_index = header.index("id") if "id" in header else None
    rows: list[Row] = []
    for number, raw in enumerate(lines[1:], start=2):
        if raw.strip() == "":
            findings.append(Finding("WARNING", number, None, "blank line skipped"))
            continue
        cells = raw.split("\t")
        row_id = cells[id_index].strip() if id_index is not None and id_index < len(cells) else None
        if len(cells) != len(header):
            findings.append(
                Finding("ERROR", number, row_id or None,
                        f"expected {len(header)} cells, found {len(cells)}")
            )
            continue
        for name, value in zip(header, cells):
            if value != value.strip():
                findings.append(
                    Finding("WARNING", number, row_id or None, f"'{name}' has leading or trailing whitespace")
                )
        rows.append(Row(number, {name: value.strip() for name, value in zip(header, cells)}))

    return Log(path, header, rows, findings)


def load_people(log_path: Path, config: Path | None = None) -> list[str]:
    if config is None:
        config = _find_config(Path(log_path).resolve().parent)
        if config is None:
            return []
    try:
        data = json.loads(Path(config).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise LogReadError(f"{config}: cannot read decision-log config ({exc})") from exc
    people = data.get("people", []) if isinstance(data, dict) else None
    if not isinstance(people, list) or not all(isinstance(p, str) and p.strip() for p in people):
        raise LogReadError(f"{config}: 'people' must be a list of non-empty strings")
    return [p.strip() for p in people]


def _find_config(start: Path) -> Path | None:
    """Walk up from start; stop after the repo root (the first folder holding .git)."""
    for folder in [start, *start.parents]:
        candidate = folder / CONFIG_RELATIVE
        if candidate.is_file():
            return candidate
        if (folder / ".git").exists():
            return None
    return None


def check_rows(log: Log, people: list[str]) -> list[Finding]:
    allowed_by = list(DEFAULT_DECIDED_BY) + list(people) + [f"agent-accepted:{p}" for p in people]
    findings: list[Finding] = []
    first_line: dict[str, int] = {}
    for row in log.rows:
        c = row.cells
        rid = c.get("id") or None
        for name in REQUIRED_COLUMNS:
            if name in c and c[name] == "":
                findings.append(Finding("ERROR", row.line, rid, f"required cell '{name}' is empty"))
        row_id = c.get("id", "")
        if row_id:
            if not ID_RE.match(row_id):
                findings.append(Finding("ERROR", row.line, rid, f"id '{row_id}' is not D followed by digits"))
            elif row_id in first_line:
                findings.append(
                    Finding("ERROR", row.line, rid, f"duplicate id (first used on line {first_line[row_id]})")
                )
            else:
                first_line[row_id] = row.line
        date = c.get("date", "")
        if date and not _valid_date(date):
            findings.append(Finding("ERROR", row.line, rid, f"date '{date}' is not a valid YYYY-MM-DD date"))
        status = c.get("status", "")
        if status and status not in STATUSES:
            findings.append(
                Finding("ERROR", row.line, rid, f"status '{status}' must be one of: {', '.join(STATUSES)}")
            )
        by = c.get("decided_by", "")
        if by and by not in allowed_by:
            findings.append(
                Finding("ERROR", row.line, rid, f"decided_by '{by}' must be one of: {', '.join(allowed_by)}")
            )
        if len(c.get("decision", "")) > LONG_DECISION_CHARS:
            findings.append(
                Finding("WARNING", row.line, rid,
                        f"decision is over {LONG_DECISION_CHARS} characters; consider moving reasoning to source")
            )
    return findings


def _valid_date(value: str) -> bool:
    if not DATE_RE.match(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def parse_refs(cell: str) -> list[str]:
    return cell.split()


def check_links(log: Log) -> list[Finding]:
    findings: list[Finding] = []
    by_id: dict[str, Row] = {}
    for row in log.rows:
        rid = row.cells.get("id", "")
        if ID_RE.match(rid) and rid not in by_id:
            by_id[rid] = row

    # A row's status decides whether its supersedes is in effect: decided and superseded
    # rows replaced what they name; a proposed row only would (pending approval); a
    # withdrawn row no longer counts, so what it names may be in force or superseded.
    superseded_by: dict[str, list[str]] = {}
    pending_by: dict[str, list[str]] = {}
    withdrawn_by: dict[str, list[str]] = {}
    edges: dict[str, list[str]] = {}
    for rid, row in by_id.items():
        for column in ("supersedes", "related"):
            for ref in parse_refs(row.cells.get(column, "")):
                if ":" in ref:
                    if column == "supersedes":
                        findings.append(Finding("ERROR", row.line, rid,
                                                f"cannot supersede a decision in another log ({ref})"))
                    else:
                        findings.append(Finding("WARNING", row.line, rid,
                                                f"related {ref} not verified (other log)"))
                    continue
                if ref == rid and column == "supersedes":
                    findings.append(Finding("ERROR", row.line, rid, "row supersedes itself"))
                    continue
                if ref not in by_id:
                    findings.append(Finding("ERROR", row.line, rid, f"{column} names {ref}, which is not in this log"))
                    continue
                if column == "supersedes":
                    link_status = row.cells.get("status", "")
                    if link_status == "proposed":
                        pending_by.setdefault(ref, []).append(rid)
                    elif link_status == "withdrawn":
                        withdrawn_by.setdefault(ref, []).append(rid)
                    else:
                        superseded_by.setdefault(ref, []).append(rid)
                    edges.setdefault(rid, []).append(ref)
                    target = by_id[ref]
                    if _id_number(rid) <= _id_number(ref):
                        findings.append(Finding("ERROR", row.line, rid,
                                                f"supersedes {ref}, which has a higher or equal id"))
                    elif _valid_date(row.cells.get("date", "")) and _valid_date(target.cells.get("date", "")) \
                            and row.cells["date"] < target.cells["date"]:
                        findings.append(Finding("ERROR", row.line, rid,
                                                f"supersedes {ref}, which is dated later ({target.cells['date']})"))

    for rid, row in by_id.items():
        status = row.cells.get("status", "")
        if rid in superseded_by and status != "superseded":
            findings.append(Finding("ERROR", row.line, rid,
                                    f"superseded by {', '.join(superseded_by[rid])} but status is '{status}'"))
        if status == "superseded" and rid not in superseded_by and rid not in withdrawn_by:
            if rid in pending_by:
                findings.append(Finding("ERROR", row.line, rid,
                                        f"status is 'superseded' but only proposed rows ({', '.join(pending_by[rid])}) "
                                        "name it; it stays in force until one is approved"))
            else:
                findings.append(Finding("ERROR", row.line, rid, "status is 'superseded' but no row supersedes it"))

    for cycle in _find_cycles(edges):
        first = by_id[cycle[0]]
        findings.append(Finding("ERROR", first.line, cycle[0],
                                f"supersedes cycle: {' -> '.join(cycle + [cycle[0]])}"))
    return findings


def _id_number(row_id: str) -> int:
    return int(row_id[1:])


def _find_cycles(edges: dict[str, list[str]]) -> list[list[str]]:
    cycles: list[list[str]] = []
    seen_sets: set[frozenset[str]] = set()
    state: dict[str, int] = {}  # 1 = on stack, 2 = done
    stack: list[str] = []

    def visit(node: str) -> None:
        state[node] = 1
        stack.append(node)
        for nxt in edges.get(node, []):
            if state.get(nxt) == 1:
                cycle = stack[stack.index(nxt):]
                key = frozenset(cycle)
                if key not in seen_sets:
                    seen_sets.add(key)
                    cycles.append(list(cycle))
            elif nxt not in state:
                visit(nxt)
        stack.pop()
        state[node] = 2

    for node in sorted(edges):
        if node not in state:
            visit(node)
    return cycles


def current_view(log: Log) -> str:
    groups: dict[str, list[Row]] = {}
    for row in log.rows:
        if row.cells.get("status") == "decided":
            groups.setdefault(row.cells.get("area", ""), []).append(row)
    if not groups:
        return "No current decisions."
    lines: list[str] = []
    for area, rows in groups.items():
        lines.append(f"{area}:")
        lines.extend(f"  {r.cells.get('id', '')}  {r.cells.get('decision', '')}" for r in rows)
    return "\n".join(lines)


def open_view(log: Log) -> str:
    rows = [r for r in log.rows if r.cells.get("status") in ("open", "proposed")]
    if not rows:
        return "No open decisions."
    return "\n".join(
        f"{r.cells.get('id', '')} [{r.cells.get('area', '')}]"
        + (" (proposed)" if r.cells.get("status") == "proposed" else "")
        + f" {r.cells.get('decision', '')}"
        for r in rows
    )


def summary(log: Log, findings: list[Finding]) -> str:
    counts = {s: 0 for s in STATUSES}
    for row in log.rows:
        status = row.cells.get("status", "")
        if status in counts:
            counts[status] += 1
    ids = [r.cells.get("id", "") for r in log.rows if ID_RE.match(r.cells.get("id", ""))]
    latest = max(ids, key=_id_number) if ids else "none"
    errors = sum(1 for f in findings if f.level == "ERROR")
    warnings = sum(1 for f in findings if f.level == "WARNING")
    text = (
        f"{len(log.rows)} rows: "
        + ", ".join(f"{s} {counts[s]}" for s in STATUSES)
        + f"; latest {latest}; {errors} errors, {warnings} warnings"
    )
    extra = [h for h in log.header if h not in ALL_COLUMNS]
    if extra:
        text += "; extra columns: " + ", ".join(extra)
    return text


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="Check a decision log (read-only).")
    parser.add_argument("log", type=Path, help="path to the decision log TSV")
    parser.add_argument("--current", action="store_true", help="list decisions in force, by area")
    parser.add_argument("--open", action="store_true", help="list open questions and proposed decisions")
    parser.add_argument("--config", type=Path, default=None,
                        help="decision-log.json with custom people (default: search up to the repo root)")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2

    try:
        log = load_log(args.log)
    except LogReadError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    missing = [c for c in ALL_COLUMNS if c not in log.header]
    if missing:
        print(f"{args.log}: not in decision-log format (missing: {', '.join(missing)}); "
              "convert it first with the decision-log skill")
        return 3

    try:
        people = load_people(args.log, args.config)
    except LogReadError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    findings = log.findings + check_rows(log, people) + check_links(log)
    ordered = sorted(
        findings,
        key=lambda f: (f.level != "ERROR", f.line if f.line is not None else 0),
    )
    for finding in ordered:
        print(finding)
    if args.current:
        print(current_view(log))
    if args.open:
        print(open_view(log))
    print(summary(log, findings))
    return 1 if any(f.level == "ERROR" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
