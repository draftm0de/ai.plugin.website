"""The message catalogue against docs/standards/messages.md: every entry has the layout in every language without technical
words, every code the scripts raise has an entry with all its facts, and no entry is unused (R7)."""
import ast
import re
import string
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
sys.path.insert(0, str(SKILLS / "_shared" / "scripts"))

import messages_base  # noqa: E402
import website_messages  # noqa: E402

OWN = {code: entry for code, entry in website_messages.CATALOGUE.items() if code not in messages_base.BASE_CATALOGUE}
GIVEN = {"plugin", "skill"}                   # filled by render_failure, not by the raise site
TECHNICAL = re.compile(r"(?i)\b(exit|traceback|json|schema|evidence|hash(es|wert)?|lock(file)?|manifest(s)?|migration(en)?|script(s)?|"
                       r"skript(e|en)?|helper|generator|stdout|stderr|sha\d*)\b")
SOURCES = [p for p in sorted(SKILLS.rglob("*.py")) if "templates" not in p.parts and p.name not in ("messages_base.py", "operator_language.py")]


def placeholders(text):
    return {name for _, name, _, _ in string.Formatter().parse(text) if name}


def needed(entry, languages=messages_base.LANGUAGES):
    """Every fact an entry uses: in its cause, its fix and its commands."""
    texts = [entry[key][language] for key in ("cause", "fix") for language in languages] + entry.get("commands", [])
    return set().union(*(placeholders(t) for t in texts)) - GIVEN


def raise_sites(function):
    """(file, line, code, keyword names or None) of every call `function('CODE', ...)` in the runtime."""
    found = []
    for path in SOURCES:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not (isinstance(node, ast.Call) and getattr(node.func, "id", getattr(node.func, "attr", None)) == function and node.args):
                continue
            codes = [c.value for c in ast.walk(node.args[0]) if isinstance(c, ast.Constant) and isinstance(c.value, str) and c.value.isupper()]
            spread = any(k.arg is None for k in node.keywords)
            for code in codes:
                found.append((path.name, node.lineno, code, None if spread else {k.arg for k in node.keywords}))
    return found


class CatalogueTests(unittest.TestCase):
    def test_every_entry_has_the_layout_in_both_languages_without_technical_words(self):
        for code, entry in OWN.items():
            for language in messages_base.LANGUAGES:
                facts = {name: "x" for name in needed(entry)}
                text = website_messages.message(website_messages.Failure(code, **facts), language, "p", "s")
                paragraphs = text.split("\n\n")
                if entry.get("commands"):          # the request ends with a colon, the commands stand in one bash block
                    self.assertEqual(len(paragraphs), 4, (code, language, text))
                    self.assertTrue(paragraphs[1].endswith(":"), (code, language, text))
                    block = paragraphs.pop(2)
                    self.assertEqual(block, "```bash\n" + "\n".join(line.format(**facts) for line in entry["commands"]) + "\n```", code)
                    self.assertFalse(any("\n" in p for p in paragraphs), (code, language, text))
                else:
                    self.assertEqual(len(paragraphs), 2, (code, language, text))
                    self.assertFalse(any("\n" in p for p in paragraphs), (code, language, text))
                self.assertNotRegex(text, r"[{}]", (code, language))
                self.assertTrue(paragraphs[1].startswith("Please " if language == "en" else "Bitte "), (code, language, text))
                for key in ("cause", "fix"):
                    wording = entry[key][language]
                    plain = re.sub(r"\{\w+\}|\S*\.(json|gitignore)\S*|/\S+", " ", wording)
                    self.assertIsNone(TECHNICAL.search(plain), (code, language, wording))
                    self.assertFalse(wording.endswith("."), (code, language, wording))
                if language == "de":
                    self.assertNotRegex(entry["cause"]["de"] + " " + entry["fix"]["de"], r"\b(Sie|Ihr|Ihre|Ihren|Ihnen)\b", code)

    def test_every_raised_code_has_an_entry_and_receives_its_facts(self):
        for file, line, code, keywords in raise_sites("Failure") + raise_sites("Conflict"):
            self.assertIn(code, website_messages.CATALOGUE, f"{file}:{line}")
            if keywords is None:
                continue
            entry = website_messages.CATALOGUE[code]
            self.assertLessEqual(needed(entry), keywords, f"{file}:{line} {code}")

    def test_every_question_has_a_wording_in_both_languages(self):
        for file, line, code, keywords in raise_sites("Ask"):
            self.assertIn(code, website_messages.QUESTIONS, f"{file}:{line}")
        for code, entry in website_messages.QUESTIONS.items():
            self.assertEqual(set(entry), set(messages_base.LANGUAGES), code)

    def test_no_entry_is_unused(self):
        used = {code for _, _, code, _ in raise_sites("Failure") + raise_sites("Conflict") + raise_sites("Ask")}
        self.assertEqual(sorted((set(OWN) | set(website_messages.QUESTIONS)) - used), [])


if __name__ == "__main__":
    unittest.main()
