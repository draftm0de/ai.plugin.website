"""optimize refusals and incomplete runs: exit code and result state (R12, R13) and the finished message of each (R7)."""
import json
import shutil
import subprocess
import sys

from tests.support import optimize_helpers as h


class StateAndExitTests(h.AuditCase):
    def test_refusals_end_with_exit_1_and_change_nothing(self):
        self.assertEqual(self.cli("audit", "--npm", str(self.npm))[0], 0)
        before = self.tracked_hashes()
        for args in (("decide", "SEO-999", "--status", "approved"), ("apply", "SEO-001"), ("propose",), ("decide",), ("apply",)):
            code, out = self.cli(*args, "--npm", str(self.npm))
            self.assertEqual(code, 1, (args, out))
        self.assertEqual(self.tracked_hashes(), before)

    def test_incomplete_and_readonly_violated_end_with_exit_1_and_keep_their_state(self):
        (self.site / "src" / "BREAK").write_text("")
        h.sh(self.root, "git", "add", "-A")
        code, out = self.cli("audit", "--npm", str(self.npm))
        self.assertEqual((code, json.loads(out)["status"]), (1, "incomplete"), out)
        (self.site / "src" / "BREAK").unlink()
        (self.site / "src" / "MUTATE").write_text("")
        code, out = self.cli("audit", "--npm", str(self.npm))
        self.assertEqual((code, json.loads(out)["status"]), (1, "readonly-violated"), out)


class MessageTests(h.AuditCase):
    """R7: the finished message in the operator language; findings stay data."""

    def assert_message(self, text, language="en"):
        start = ("The optimize action could not be completed, because " if language == "en"
                 else "Die Aktion optimize konnte nicht abgeschlossen werden, weil ")
        self.assertTrue(text.startswith(start), text)
        self.assertIn("/website-manager:optimize", text)
        self.assertIn("$website-manager:optimize", text)

    def test_a_refusal_goes_to_stderr_and_nothing_to_stdout(self):
        self.audit()
        done = subprocess.run([sys.executable, "-B", str(h.AUDIT), "--root", str(self.root), "decide", "SEO-999",
                               "--status", "approved", "--language", "de"], capture_output=True, text=True, cwd=self.tmp)
        self.assertEqual((done.returncode, done.stdout), (1, ""), done.stderr)
        self.assert_message(done.stderr, "de")
        self.assertIn("es keinen Befund 'SEO-999' gibt. Es wurde nichts geändert.", done.stderr)

    def test_an_incomplete_audit_names_the_missing_packages_and_says_that_a_report_was_written(self):
        shutil.rmtree(self.site / "node_modules")
        code, out = self.cli("audit", "--npm", str(self.npm), "--language", "de")
        result = json.loads(out)
        self.assertEqual((code, result["status"], result["code"]), (1, "incomplete", "AUDIT_NEEDS_PACKAGES"), out)
        self.assert_message(result["message"], "de")
        self.assertIn("```bash\nnpm ci\n```", result["message"])
        self.assertIn("Ein Bericht wurde geschrieben", result["message"])
        self.assertNotIn("failure", result)

    def test_a_failed_build_and_a_changing_check_are_named(self):
        (self.site / "src" / "BREAK").write_text("")
        h.sh(self.root, "git", "add", "-A")
        result = json.loads(self.cli("audit", "--npm", str(self.npm))[1])
        self.assertEqual(result["code"], "AUDIT_BUILD_FAILED", result)
        self.assert_message(result["message"])
        (self.site / "src" / "BREAK").unlink()
        (self.site / "src" / "MUTATE").write_text("")
        result = json.loads(self.cli("audit", "--npm", str(self.npm))[1])
        self.assertEqual(result["code"], "AUDIT_CHANGED_FILES", result)
        self.assertTrue(result["message"].startswith("The optimize action was stopped, because "), result["message"])
        self.assertIn("src/touched.txt", result["message"])

    def test_results_with_findings_carry_no_failure_message(self):
        result = json.loads(self.cli("audit", "--npm", str(self.npm))[1])
        self.assertNotIn("message", result)
        self.set_content([{"url": "/", "description": ""}], commit=True)
        code, out = self.cli("audit", "--npm", str(self.npm))
        self.assertEqual((code, json.loads(out)["status"]), (1, "errors"))
        self.assertNotIn("message", json.loads(out))
