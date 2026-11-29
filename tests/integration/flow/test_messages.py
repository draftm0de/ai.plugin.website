"""Guided flow refusals: JSON state and exit code (R30 to R33) and the finished message of each (R7)."""
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.support import flow_helpers as f
from site_common import flowstate
import flow
from tests.support.context import CONTEXT


def run(root, *argv):
    done = subprocess.run([sys.executable, "-B", str(f.FLOW), *argv, "--root", str(root)], capture_output=True, text=True)
    return done.returncode, done.stdout, done.stderr


class StateAndExitTests(unittest.TestCase):
    def test_refusals_are_json_with_state_stop_and_exit_1(self):
        root = f.project()
        empty = Path(tempfile.mkdtemp()).resolve()
        for argv in (("brief-confirm", "--site", f.SITE, "--statement", "yes"), ("brief-confirm", "--site", f.SITE),
                     ("design-new", "--site", f.SITE), ("design-feedback", "--site", f.SITE, "--text", "x"),
                     ("implement-start", "--site", f.SITE), ("record-checks", "--site", f.SITE),
                     ("brief-save", "--site", f.SITE, "--file", str(root / "missing.json"))):
            code, out, err = run(root, *argv)
            self.assertEqual((code, json.loads(out)["state"]), (1, "stop"), (argv, out, err))
        code, out, err = run(empty, "brief-confirm", "--site", f.SITE, "--statement", "yes")
        self.assertEqual((code, json.loads(out)["state"]), (1, "stop"), (out, err))
        self.assertEqual(list(empty.iterdir()), [])

    def test_status_stays_a_successful_read(self):
        code, out, err = run(f.project(), "status", "--site", f.SITE)
        self.assertEqual((code, err), (0, ""), out)


class MessageTests(unittest.TestCase):
    """R7: the finished message in the JSON of a stop, for the calling skill and in the operator language."""

    def test_the_message_speaks_about_the_calling_skill_in_both_languages(self):
        root = f.project()
        for skill, language, start in (("brief", "en", "The brief action could not be completed, because "),
                                       ("design", "de", "Die Aktion design konnte nicht abgeschlossen werden, weil ")):
            code, out, err = run(root, "brief-confirm", "--site", f.SITE, "--statement", "ja", "--skill", skill, "--language", language)
            report = json.loads(out)
            self.assertEqual((code, report["code"], err), (1, "BRIEF_NONE", ""), out)
            first, second = report["message"].split("\n\n")
            self.assertTrue(first.startswith(start), first)
            self.assertIn(f"/website-manager:{skill}", second)
            self.assertIn(f"$website-manager:{skill}", second)

    def test_a_missing_project_points_to_setup(self):
        code, out, _ = run(Path(tempfile.mkdtemp()).resolve(), "design-new", "--site", f.SITE)
        report = json.loads(out)
        self.assertEqual((code, report["code"]), (1, "SITE_LIST_MISSING"), out)
        self.assertIn("/website-manager:setup", report["message"])

    def test_an_ambiguous_site_is_a_question_in_the_operator_language(self):
        root = f.project()
        f.h.static_setup.execute(f.h.opts("create", "other", root), f.h.FakeRunner())
        code, out, _ = run(root, "design-new", "--language", "de")
        report = json.loads(out)
        self.assertEqual((code, report["state"], report["question"]), (2, "ask", "Welche Website meinst du?"), out)

    def test_a_bad_call_is_a_finished_message_on_stderr(self):
        code, out, err = run(f.project(), "nonsense", "--language", "de", "--skill", "brief")
        self.assertEqual((code, out), (1, ""), err)
        self.assertTrue(err.startswith("Die Aktion brief konnte nicht abgeschlossen werden, weil der Aufruf"), err)

    def test_a_save_that_failed_part_way_names_what_was_written(self):
        root = f.project()
        real, calls = flowstate.write_atomic, []

        def second_fails(*args):
            calls.append(None)
            if len(calls) == 2:
                raise OSError("injected")
            return real(*args)
        document = root / "brief.json"
        document.write_text(json.dumps(f.brief()))
        out = io.StringIO()
        with mock.patch.object(flowstate, "write_atomic", second_fails):
            code = flow.main(["brief-save", "--root", str(root), "--site", f.SITE, "--file", str(document)], out, io.StringIO())
        report = json.loads(out.getvalue())
        self.assertEqual((code, report["state"]), (1, "stop"), report)
        history = root / ".project" / "website" / f.SITE / "brief-history" / "r001.json"
        self.assertTrue(history.is_file())
        self.assertIn(f"These were already written: {history}.", report["message"])

    def test_open_points_of_the_brief_are_named_in_the_operator_language(self):
        root = f.project()
        flowstate.brief_save(root, f.SITE, f.brief(site_language=f.field(None, "open"), tone=f.field(None, "open")))
        code, out, _ = run(root, "brief-confirm", "--site", f.SITE, "--statement", "ja", "--language", "de")
        report = json.loads(out)
        self.assertEqual((code, report["code"]), (1, "BRIEF_OPEN_FIELDS"), out)
        self.assertIn("Tonfall, Sprache der Website", report["message"])
        self.assertIn("site_language", report["detail"])

    def test_an_invalid_brief_names_the_points_to_correct_in_plain_words(self):
        root = f.project()
        document = root / "brief.json"
        document.write_text(json.dumps(f.brief(purpose=f.field("", "confirmed"), site_language=f.field("German"))))
        code, out, _ = run(root, "brief-save", "--site", f.SITE, "--file", str(document), "--language", "de")
        report = json.loads(out)
        self.assertEqual((code, report["state"], report["code"]), (1, "stop", "BRIEF_INVALID"), out)
        first, second = report["message"].split("\n\n")
        self.assertIn(": Zweck braucht einen Wert; die Sprache der Website braucht ein Kürzel wie de, en oder pt-BR. ", second)
        self.assertNotRegex(report["message"], "purpose|site_language|field")
        self.assertIn("site_language", report["detail"])

    def test_many_points_are_cut_off_with_their_number(self):
        root = f.project()
        document = root / "brief.json"
        empty = {name: f.field("", "confirmed") for name in ("purpose", "audience", "offer", "message", "tone")}
        document.write_text(json.dumps(f.brief(**empty)))
        message = json.loads(run(root, "brief-save", "--site", f.SITE, "--file", str(document))[1])["message"]
        self.assertIn("save the brief again: purpose needs a value; target audience needs a value; offer needs a value; "
                      "and 2 more points. ", message)

    def test_rejected_design_variants_name_what_to_correct(self):
        root = f.confirmed_project()
        flowstate.design_new(CONTEXT, root, f.SITE)
        f.write_variants(root, 1, a=f.page_a(primary="#000000"), b=f.page_b(extra="<script>x()</script>"))
        code, out, _ = run(root, "design-register", "--site", f.SITE, "--revision", "1", "--language", "de")
        report = json.loads(out)
        self.assertEqual((code, report["state"], report["code"]), (1, "stop", "DESIGN_REJECTED"), out)
        second = report["message"].split("\n\n")[1]
        self.assertIn("Variante A braucht die bestätigte Hauptfarbe #2f6f5e", second)
        self.assertIn("Variante B muss ohne Programmcode auskommen", second)
        self.assertIn("A.html", report["detail"])
        f.write_variants(root, 1, a=f.page_a(extra="<p>95 % erfolgreich</p>"))
        message = json.loads(run(root, "design-register", "--site", f.SITE, "--revision", "1", "--language", "de")[1])["message"]
        self.assertIn("in Variante A muss ein Prozentwert als offene Angabe markiert sein ('95 % erfolgreich')", message)


if __name__ == "__main__":
    unittest.main()
