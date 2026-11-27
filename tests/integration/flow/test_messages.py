"""Guided flow refusals: JSON state and exit code (R30 to R33) and the finished message of each (R7)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.support import flow_helpers as f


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


if __name__ == "__main__":
    unittest.main()
