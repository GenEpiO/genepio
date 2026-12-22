"""Tests for check_decision_log.py (stdlib unittest).

Run from the repo root:
    python -m unittest discover -s .claude/skills/decision-log/tests -v
"""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_decision_log import (  # noqa: E402
    ALL_COLUMNS,
    LogReadError,
    check_links,
    check_rows,
    load_log,
    current_view,
    load_people,
    main,
    open_view,
    parse_refs,
    summary,
)


def valid_row(id: str = "D001", **overrides: str) -> list[str]:
    values = {c: "" for c in ALL_COLUMNS}
    values.update(
        id=id,
        date="2026-12-15",
        area="test",
        decision="Do X.",
        reason="Because Y.",
        decided_by="human",
        status="decided",
    )
    values.update(overrides)
    return [values[c] for c in ALL_COLUMNS]


def write_log(
    tmp: Path,
    rows: list[list[str]],
    header: list[str] = ALL_COLUMNS,
    newline: str = "\n",
    bom: bool = False,
    encoding: str = "utf-8",
    name: str = "decisions.tsv",
) -> Path:
    lines = ["\t".join(header)] + ["\t".join(r) for r in rows]
    text = newline.join(lines) + newline
    data = text.encode(encoding)
    if bom:
        data = b"\xef\xbb\xbf" + data
    path = tmp / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def levels(findings) -> list[str]:
    return [f.level for f in findings]


class TmpCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def all_findings(self, log, people=()):
        return log.findings + check_rows(log, list(people))


class LoadAndRowTests(TmpCase):
    def test_valid_log_has_no_findings(self):
        p = write_log(self.tmp, [valid_row("D001"), valid_row("D002")])
        log = load_log(p)
        self.assertEqual(self.all_findings(log), [])
        self.assertEqual(len(log.rows), 2)

    def test_crlf_only_is_fine(self):
        p = write_log(self.tmp, [valid_row("D001"), valid_row("D002")], newline="\r\n")
        self.assertEqual(self.all_findings(load_log(p)), [])

    def test_mixed_line_endings_warn(self):
        p = self.tmp / "decisions.tsv"
        header = "\t".join(ALL_COLUMNS)
        text = header + "\r\n" + "\t".join(valid_row("D001")) + "\n" + "\t".join(valid_row("D002")) + "\n"
        p.write_bytes(text.encode("utf-8"))
        findings = self.all_findings(load_log(p))
        self.assertEqual(levels(findings), ["WARNING"])
        self.assertIn("mixed line endings", findings[0].message)

    def test_bom_warns(self):
        p = write_log(self.tmp, [valid_row()], bom=True)
        log = load_log(p)
        self.assertEqual(log.header[0], "id")
        findings = self.all_findings(log)
        self.assertEqual(levels(findings), ["WARNING"])
        self.assertIn("BOM", findings[0].message)

    def test_non_utf8_file_raises_logreaderror(self):
        p = write_log(self.tmp, [valid_row(decision="Store at 4 °C")], encoding="cp1252")
        with self.assertRaisesRegex(LogReadError, "not valid UTF-8"):
            load_log(p)

    def test_missing_file_raises_logreaderror(self):
        with self.assertRaises(LogReadError):
            load_log(self.tmp / "nope.tsv")

    def test_columns_read_by_name(self):
        header = list(reversed(ALL_COLUMNS))
        row = list(reversed(valid_row()))
        log = load_log(write_log(self.tmp, [row], header=header))
        self.assertEqual(self.all_findings(log), [])
        self.assertEqual(log.rows[0].cells["status"], "decided")

    def test_extra_column_allowed(self):
        log = load_log(write_log(self.tmp, [valid_row() + ["ana"]], header=ALL_COLUMNS + ["owner"]))
        self.assertEqual(self.all_findings(log), [])
        self.assertEqual(log.rows[0].cells["owner"], "ana")

    def test_missing_required_column_errors(self):
        i = ALL_COLUMNS.index("status")
        header = ALL_COLUMNS[:i] + ALL_COLUMNS[i + 1 :]
        row = valid_row()
        row = row[:i] + row[i + 1 :]
        findings = load_log(write_log(self.tmp, [row], header=header)).findings
        errors = [f for f in findings if f.level == "ERROR"]
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].line, 1)
        self.assertIn("status", errors[0].message)

    def test_duplicate_column_errors(self):
        header = ALL_COLUMNS + ["area"]
        findings = load_log(write_log(self.tmp, [valid_row() + ["x"]], header=header)).findings
        self.assertIn("ERROR", levels(findings))
        self.assertTrue(any("area" in f.message for f in findings))

    def test_short_row_errors_and_is_excluded(self):
        log = load_log(write_log(self.tmp, [valid_row()[:11]]))
        self.assertEqual(levels(log.findings), ["ERROR"])
        self.assertIn("expected 12 cells, found 11", log.findings[0].message)
        self.assertEqual(len(log.rows), 0)

    def test_quotes_are_literal(self):
        log = load_log(write_log(self.tmp, [valid_row(decision='Use "label" not ID')]))
        self.assertEqual(log.rows[0].cells["decision"], 'Use "label" not ID')
        self.assertEqual(self.all_findings(log), [])

    def test_padded_status_warns_only(self):
        log = load_log(write_log(self.tmp, [valid_row(status="decided ")]))
        self.assertEqual(levels(log.findings), ["WARNING"])
        self.assertEqual(check_rows(log, []), [])

    def test_blank_lines(self):
        p = self.tmp / "decisions.tsv"
        lines = ["\t".join(ALL_COLUMNS), "\t".join(valid_row("D001")), "", "\t".join(valid_row("D002"))]
        p.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        log = load_log(p)
        self.assertEqual(levels(log.findings), ["WARNING"])
        self.assertEqual(log.findings[0].line, 3)
        self.assertEqual(len(log.rows), 2)

    def test_empty_required_cell_errors(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row(reason="")])))
        self.assertEqual(levels(findings), ["ERROR"])
        self.assertIn("reason", findings[0].message)

    def test_bad_id_errors(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row("D1a")])))
        self.assertEqual(levels(findings), ["ERROR"])

    def test_duplicate_id_errors_on_second(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row("D001"), valid_row("D001")])))
        self.assertEqual(levels(findings), ["ERROR"])
        self.assertEqual(findings[0].line, 3)
        self.assertIn("line 2", findings[0].message)

    def test_bad_date_errors(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row(date="2026-02-30")])))
        self.assertEqual(levels(findings), ["ERROR"])

    def test_bad_status_errors(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row(status="Decided")])))
        self.assertEqual(levels(findings), ["ERROR"])
        for word in ("open", "proposed", "decided", "superseded", "withdrawn"):
            self.assertIn(word, findings[0].message)

    def test_proposed_status_is_valid(self):
        findings = self.all_findings(load_log(write_log(self.tmp, [valid_row(status="proposed")])))
        self.assertEqual(findings, [])

    # A row's status decides whether its supersedes is in effect: decided/superseded rows
    # replaced what they name; proposed rows would replace it (pending); withdrawn rows
    # no longer count, so what they name may be in force or superseded.
    def full(self, rows):
        log = load_log(write_log(self.tmp, rows))
        return check_rows(log, []) + check_links(log)

    def test_proposed_row_names_what_it_would_replace(self):
        rows = [valid_row("D001"), valid_row("D002", status="proposed", supersedes="D001")]
        self.assertEqual(self.full(rows), [])

    def test_proposal_alone_does_not_justify_superseded(self):
        rows = [valid_row("D001", status="superseded"), valid_row("D002", status="proposed", supersedes="D001")]
        findings = self.full(rows)
        self.assertEqual(levels(findings), ["ERROR"])
        self.assertIn("only proposed", findings[0].message)

    def test_rejected_proposal_leaves_target_in_force(self):
        rows = [valid_row("D001"), valid_row("D002", status="withdrawn", supersedes="D001")]
        self.assertEqual(self.full(rows), [])

    def test_withdrawn_replacement_may_leave_target_superseded(self):
        rows = [valid_row("D001", status="superseded"), valid_row("D002", status="withdrawn", supersedes="D001")]
        self.assertEqual(self.full(rows), [])

    def test_proposal_approved_with_changes(self):
        rows = [valid_row("D001", status="superseded"),
                valid_row("D002", status="withdrawn", supersedes="D001"),
                valid_row("D003", supersedes="D001", related="D002")]
        self.assertEqual(self.full(rows), [])

    def test_proposal_approved_as_written(self):
        rows = [valid_row("D001", status="superseded"), valid_row("D002", supersedes="D001")]
        self.assertEqual(self.full(rows), [])

    def test_decided_by_defaults_and_people(self):
        log = load_log(write_log(self.tmp, [valid_row(decided_by="curator")]))
        self.assertEqual(levels(check_rows(log, [])), ["ERROR"])
        self.assertEqual(check_rows(log, ["curator"]), [])
        log2 = load_log(write_log(self.tmp, [valid_row(decided_by="agent-accepted:curator")], name="b.tsv"))
        self.assertEqual(check_rows(log2, ["curator"]), [])
        log3 = load_log(write_log(self.tmp, [valid_row(decided_by="agent-accepted:bob")], name="c.tsv"))
        self.assertEqual(levels(check_rows(log3, ["curator"])), ["ERROR"])
        for value in ("human", "agent-accepted", "agent"):
            log4 = load_log(write_log(self.tmp, [valid_row(decided_by=value)], name=f"{value}.tsv"))
            self.assertEqual(check_rows(log4, []), [])

    def test_long_decision_warns(self):
        log = load_log(write_log(self.tmp, [valid_row("D001", decision="x" * 601), valid_row("D002", decision="x" * 600)]))
        findings = check_rows(log, [])
        self.assertEqual(levels(findings), ["WARNING"])
        self.assertEqual(findings[0].id, "D001")

    def test_load_people_walks_up(self):
        (self.tmp / ".claude").mkdir()
        (self.tmp / ".claude" / "decision-log.json").write_text('{"people": ["curator"]}', encoding="utf-8")
        p = write_log(self.tmp / "a" / "docs", [valid_row()])
        self.assertEqual(load_people(p), ["curator"])

    def test_load_people_stops_at_repo_root(self):
        # A config above the repo root (e.g. the user's home ~/.claude) must not apply.
        (self.tmp / ".claude").mkdir()
        (self.tmp / ".claude" / "decision-log.json").write_text('{"people": ["outsider"]}', encoding="utf-8")
        (self.tmp / "repo" / ".git").mkdir(parents=True)
        p = write_log(self.tmp / "repo" / "docs", [valid_row()])
        self.assertEqual(load_people(p), [])

    def test_load_people_bad_json_raises(self):
        cfg = self.tmp / "cfg.json"
        cfg.write_text("{not json", encoding="utf-8")
        with self.assertRaises(LogReadError):
            load_people(write_log(self.tmp, [valid_row()]), config=cfg)


class LinkTests(TmpCase):
    def links(self, rows):
        return check_links(load_log(write_log(self.tmp, rows)))

    def test_valid_supersede_chain(self):
        rows = [valid_row("D001", status="superseded"), valid_row("D002", supersedes="D001", related="D001")]
        self.assertEqual(self.links(rows), [])

    def test_parse_refs(self):
        self.assertEqual(parse_refs(" D001  D002 "), ["D001", "D002"])
        self.assertEqual(parse_refs(""), [])

    def test_unknown_ref_errors(self):
        findings = self.links([valid_row("D001", related="D009")])
        self.assertEqual(levels(findings), ["ERROR"])
        self.assertIn("D009", findings[0].message)

    def test_self_supersede_errors(self):
        findings = self.links([valid_row("D001", status="superseded", supersedes="D001")])
        self.assertIn("ERROR", levels(findings))
        self.assertTrue(any("itself" in f.message for f in findings))

    def test_target_not_marked_superseded(self):
        findings = self.links([valid_row("D001"), valid_row("D002", supersedes="D001")])
        self.assertEqual(levels(findings), ["ERROR"])
        self.assertEqual(findings[0].line, 2)

    def test_orphan_superseded_errors(self):
        findings = self.links([valid_row("D001", status="superseded")])
        self.assertEqual(levels(findings), ["ERROR"])

    def test_superseder_must_have_higher_id(self):
        rows = [valid_row("D001", supersedes="D002"), valid_row("D002", status="superseded")]
        self.assertEqual(levels(self.links(rows)), ["ERROR"])

    def test_superseder_must_not_be_earlier(self):
        rows = [valid_row("D001", status="superseded", date="2026-12-10"),
                valid_row("D002", supersedes="D001", date="2026-12-01")]
        self.assertEqual(levels(self.links(rows)), ["ERROR"])

    def test_cycle_errors(self):
        rows = [valid_row("D002", status="superseded", supersedes="D003"),
                valid_row("D003", status="superseded", supersedes="D002")]
        findings = self.links(rows)
        self.assertTrue(any("cycle" in f.message for f in findings))

    def test_prefixed_related_warns(self):
        findings = self.links([valid_row("D001", related="master_schema_script:D017")])
        self.assertEqual(levels(findings), ["WARNING"])
        self.assertIn("not verified", findings[0].message)

    def test_prefixed_supersedes_errors(self):
        findings = self.links([valid_row("D001", supersedes="other:D017")])
        self.assertEqual(levels(findings), ["ERROR"])


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_decision_log.py"


class CliTests(TmpCase):
    def test_current_view_groups_by_area(self):
        rows = [valid_row("D001", area="b", decision="First."),
                valid_row("D002", area="a", decision="Second."),
                valid_row("D003", area="b", status="superseded", decision="Old."),
                valid_row("D004", area="b", supersedes="D003", decision="Third.")]
        text = current_view(load_log(write_log(self.tmp, rows)))
        self.assertLess(text.index("b:"), text.index("a:"))
        self.assertIn("D004", text)
        self.assertNotIn("D003", text)

    def test_open_view_none(self):
        self.assertEqual(open_view(load_log(write_log(self.tmp, [valid_row()]))), "No open decisions.")

    def test_open_view_lists_open(self):
        text = open_view(load_log(write_log(self.tmp, [valid_row("D066", status="open", area="menus")])))
        self.assertIn("D066 [menus]", text)

    def test_open_view_lists_proposed_marked(self):
        rows = [valid_row("D001", status="open"), valid_row("D002", status="proposed", area="menus")]
        text = open_view(load_log(write_log(self.tmp, rows)))
        self.assertIn("D001 [", text)
        self.assertIn("D002 [menus] (proposed)", text)

    def test_summary_line(self):
        rows = [valid_row("D001", status="open"),
                valid_row("D002", status="superseded"),
                valid_row("D010", supersedes="D002")]
        log = load_log(write_log(self.tmp, rows))
        self.assertEqual(
            summary(log, []),
            "3 rows: open 1, proposed 0, decided 1, superseded 1, withdrawn 0; latest D010; 0 errors, 0 warnings",
        )

    def test_summary_lists_extra_columns(self):
        log = load_log(write_log(self.tmp, [valid_row() + ["ana"]], header=ALL_COLUMNS + ["owner"]))
        self.assertTrue(summary(log, []).endswith("; extra columns: owner"))

    def test_summary_empty_log(self):
        log = load_log(write_log(self.tmp, []))
        self.assertIn("latest none", summary(log, []))

    def test_cli_exit_codes(self):
        ok = write_log(self.tmp, [valid_row()], name="ok.tsv")
        warn = write_log(self.tmp, [valid_row()], bom=True, name="warn.tsv")
        bad = write_log(self.tmp, [valid_row(status="nope")], name="bad.tsv")
        self.assertEqual(self.run_main([str(ok)])[0], 0)
        self.assertEqual(self.run_main([str(warn)])[0], 0)
        code, out, _ = self.run_main([str(bad)])
        self.assertEqual(code, 1)
        self.assertIn("ERROR", out)

    def test_cli_errors_print_before_warnings(self):
        bad = write_log(self.tmp, [valid_row("D001", decision="x" * 601), valid_row("D002", status="nope")])
        out = self.run_main([str(bad)])[1]
        self.assertLess(out.index("ERROR"), out.index("WARNING"))

    def test_cli_exit_2_on_unreadable_file(self):
        code, out, err = self.run_main([str(self.tmp / "missing.tsv")])
        self.assertEqual(code, 2)
        self.assertIn("ERROR:", err)
        self.assertNotIn("Traceback", err + out)

    def test_cli_exit_2_on_bad_config(self):
        cfg = self.tmp / "cfg.json"
        cfg.write_text("{not json", encoding="utf-8")
        log = write_log(self.tmp, [valid_row()])
        self.assertEqual(self.run_main([str(log), "--config", str(cfg)])[0], 2)

    def test_views_survive_non_ascii_on_cp1252_stdout(self):
        log = write_log(self.tmp, [valid_row(decision="Range 5 μL at 4 °C")])
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), str(log), "--current"],
            env={**os.environ, "PYTHONIOENCODING": "cp1252"},
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
        self.assertIn("μL".encode("utf-8"), proc.stdout)


class ReviewFixTests(TmpCase):
    def test_old_format_header_exits_3_without_row_errors(self):
        # Header shaped like a pre-conversion log: every required column, but no
        # supersedes / related / notes_editable.
        header = ["id", "date", "area", "decision", "reason", "cost_if_wrong", "decided_by", "status", "source"]
        row = ["D001", "2026-11-16", "master", "Do X.", "Because.", "", "curator", "superseded by D038", "design"]
        code, out, _ = self.run_main([str(write_log(self.tmp, [row], header=header))])
        self.assertEqual(code, 3)
        self.assertIn("not in decision-log format", out)
        self.assertIn("supersedes, related, notes_editable", out)
        self.assertNotIn("curator", out)

    def test_line_separator_in_cell_does_not_split_row(self):
        log = load_log(write_log(self.tmp, [valid_row("D001", decision="Pasted\u2028text"), valid_row("D002")]))
        self.assertEqual([r.cells["id"] for r in log.rows], ["D001", "D002"])
        self.assertEqual(log.rows[1].line, 3)
        self.assertEqual([f for f in log.findings if f.level == "ERROR"], [])


if __name__ == "__main__":
    unittest.main()
