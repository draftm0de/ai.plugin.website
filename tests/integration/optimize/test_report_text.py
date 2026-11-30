"""R37: `audit.py report` prints the whole report of a call from the work list and the results of that call. Fictional."""
import json
import unittest

from tests.support import optimize_helpers as h
import findings
import run_report


class Wording(unittest.TestCase):
    def test_every_criterion_has_german_wording_and_every_manual_point(self):
        import audit
        self.assertEqual(set(run_report.GERMAN), set(findings.CATALOG))
        self.assertEqual(len(run_report.GERMAN_MANUAL), len(audit.MANUAL))


class Report(h.AuditCase):
    CLAIM = "Seit 2010 in Wien"

    def save(self, name, *args):
        code, out = self.cli(*args)
        path = self.tmp / name
        path.write_text(out)
        return path

    def test_the_report_holds_every_part_in_the_operator_language_and_writes_nothing(self):
        editorial = self.tmp / "editorial.json"
        editorial.write_text(json.dumps([{"criterion": "editorial.lead", "location": "/", "title": "Einleitung | doppelt",
                                          "evidence": "gelesen", "proposal": {"summary": "Kürzen", "kind": "opinion"}}]))
        run = self.save("audit.json", "audit", "--npm", str(self.npm), "--editorial", str(editorial), "--language", "de")
        dist = self.site / "dist"
        dist.mkdir(exist_ok=True)
        (dist / "index.html").write_text(f"<p>{self.CLAIM}</p>")
        claims = self.tmp / "claims.json"
        claims.write_text(json.dumps([{"location": "/", "text": self.CLAIM}]))
        self.cli("claims", "--file", str(claims))
        view = {"scheme": "light", "texts": [], "unnamed": [], "hiddenFocusable": [], "positiveTabindex": [], "focusable": []}
        results = self.tmp / "results.json"
        results.write_text(json.dumps({"pages": [{"url": "/", "views": [{"view": view}, {"view": {**view, "scheme": "dark"}}]}]}))
        seen = self.save("browser.json", "browser", "--results", str(results), "--language", "de")
        before = self.stored()
        code, text = self.cli("report", "--run", str(run), "--browser-run", str(seen), "--language", "de")
        self.assertEqual((code, self.stored()), (0, before), text)
        for needle in ("**Prüfung von fx.test:", "| ID | Wo | Befund | Vorschlag | Priorität | Stand |", "Einleitung \\| doppelt (redaktionell)",
                       "| neu |", "In diesem Lauf wurde nichts erledigt.", f"CL-001 (/): „{self.CLAIM}“", "Im Browser geprüft",
                       "- Farbkontrast: /", "Das kannst nur du prüfen:", "Search Console, Bing Webmaster und DNS", "Die Screenreader-Prüfung ist nicht gelaufen."):
            self.assertIn(needle, text)
        for finding in self.state()["findings"]:
            self.assertIn(f"| {finding['id']} |", text)
            if finding["family"] != "editorial":
                self.assertIn(run_report.GERMAN[finding["criterion"]][0], text)
        code, text = self.cli("report", "--run", str(run))
        self.assertIn("The browser checks did not run in this call.", text)

    def test_states_done_findings_and_rejections_are_named(self):
        self.audit()
        first, second = [f["id"] for f in self.state()["findings"]][:2]
        self.decide([first], "approved")
        self.decide([second], "wont-do", reason="so lassen")
        state = self.state()
        done = {"id": "SEO-099", "title": "title is long", "location": "(site)", "family": "seo", "criterion": "seo.title-too-long"}
        text = run_report.render("de", state, [{"site": "fx.test", "new": [], "done": [done]}], None, "website-manager")
        self.assertIn("freigegeben, noch nicht erledigt", text)
        self.assertIn("Früher abgelehnt: 1", text)
        self.assertNotIn(f"| {second} |", text)
        self.assertIn("In diesem Lauf erledigt:\n- SEO-099 (ganze Website): Titel ist lang", text)

    def test_a_file_that_is_not_a_result_of_this_site_is_refused(self):
        self.audit()
        wrong = self.tmp / "other.json"
        for content in ("[]", json.dumps({"site": "other"}), "no json"):
            wrong.write_text(content)
            code, out = self.cli("report", "--run", str(wrong))
            self.assertEqual(code, 1, out)
        self.assertEqual(self.cli("report")[0], 1)


if __name__ == "__main__":
    unittest.main()
