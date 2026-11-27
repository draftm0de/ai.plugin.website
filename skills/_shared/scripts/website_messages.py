"""Wording of every failure and question of Website Manager, in each supported language (docs/standards/messages.md).

The scripts raise a Failure of messages_base with a code of this catalogue and its facts; the layout of a message lives only
in messages_base.py. A cause
is a clause after "because", a fix a sentence without its final dot that starts with "Please"/"Bitte".
Facts are paths, addresses and names taken from the person's project; no fact is called code, language, plugin, skill,
catalogue, changed or stopped. What was already changed is handed in as the fact `changed` (see `changed`).
"""
import json

import messages_base
from messages_base import BASE_CATALOGUE, LAYOUT, Failure, pick_language, render_failure


def _entry(cause_en, cause_de, fix_en, fix_de):
    return {"cause": {"en": cause_en, "de": cause_de}, "fix": {"en": fix_en, "de": fix_de}}


_SETUP_FIRST = ("Please call /{plugin}:setup (in Codex: ${plugin}:setup) first",
                "Bitte rufe zuerst /{plugin}:setup (in Codex: ${plugin}:setup) auf")
_REPAIR_FILE = ("Please repair that file by hand", "Bitte repariere diese Datei von Hand")
_REPAIR_LIST = ("Please correct that entry in the file yourself; nothing is converted automatically",
                "Bitte korrigiere diesen Eintrag selbst in der Datei; nichts wird automatisch umgewandelt")
_REPAIR_ADDRESS = ("Please make both places name the same address yourself; nothing is repaired automatically",
                   "Bitte sorge selbst dafür, dass beide Stellen dieselbe Adresse nennen; nichts wird automatisch repariert")

CATALOGUE = {
    **BASE_CATALOGUE,
    # ---- shared: project files, site list, site selection
    'PLUGIN_INCOMPLETE': _entry(
        "the plugin installation is incomplete: {path} is missing", "die Plugin-Installation unvollständig ist: {path} fehlt",
        "Please reinstall the {plugin} plugin", "Bitte installiere das Plugin {plugin} neu"),
    'FILE_NOT_JSON': _entry(
        "the file {path} is damaged and cannot be read", "die Datei {path} beschädigt ist und nicht gelesen werden kann", *_REPAIR_FILE),
    'FILE_WRONG_CONTENT': _entry(
        "the file {path} does not have the expected content", "die Datei {path} nicht den erwarteten Inhalt hat", *_REPAIR_FILE),
    'SCHEMA_COPY_MISSING': _entry(
        "the file {path} is missing", "die Datei {path} fehlt", *_SETUP_FIRST),
    'SITE_LIST_MISSING': _entry(
        "no website project is set up here ({path} does not exist)",
        "hier kein Website-Projekt eingerichtet ist ({path} existiert nicht)", *_SETUP_FIRST),
    'SITE_LIST_EMPTY': _entry(
        "the website list {path} names no website yet", "die Website-Liste {path} noch keine Website nennt", *_SETUP_FIRST),
    'SITE_LIST_KIND': _entry(
        "the website list {path} uses the website type {value}, which is not supported (only astro-static is)",
        "die Website-Liste {path} den Website-Typ {value} verwendet, der nicht unterstützt wird (nur astro-static)", *_REPAIR_LIST),
    'SITE_LIST_UNKNOWN_SETTING': _entry(
        "the website list {path} contains the setting {name}, which is not supported",
        "die Website-Liste {path} die Einstellung {name} enthält, die nicht unterstützt wird", *_REPAIR_LIST),
    'SITE_LIST_VERSION': _entry(
        "the website list {path} has a format this version does not read",
        "die Website-Liste {path} ein Format hat, das diese Version nicht liest", *_REPAIR_LIST),
    'SITE_LIST_MISSING_SETTING': _entry(
        "the website list {path} lacks the setting {name}", "in der Website-Liste {path} die Einstellung {name} fehlt", *_REPAIR_LIST),
    'SITE_LIST_TAKEN': _entry(
        "the website list {path} uses {value} for more than one website",
        "die Website-Liste {path} den Wert {value} für mehr als eine Website verwendet", *_REPAIR_LIST),
    'SITE_LIST_BAD_VALUE': _entry(
        "the setting {name} in the website list {path} has a value that is not allowed",
        "die Einstellung {name} in der Website-Liste {path} einen unzulässigen Wert hat", *_REPAIR_LIST),
    'SITE_ADDRESS_DIFFERS': _entry(
        "{path} contradicts the website list for the website {site}: it has the address {have} instead of {want}",
        "{path} der Website-Liste für die Website {site} widerspricht: dort steht die Adresse {have} statt {want}", *_REPAIR_ADDRESS),
    'SITE_ADDRESS_MISSING': _entry(
        "{path} contradicts the website list for the website {site}: it has no address, but {want} is required",
        "{path} der Website-Liste für die Website {site} widerspricht: dort steht keine Adresse, verlangt ist {want}", *_REPAIR_ADDRESS),
    'SITE_ADDRESS_UNEXPECTED': _entry(
        "{path} contradicts the website list for the website {site}: it has the address {have}, but no domain is recorded in the list",
        "{path} der Website-Liste für die Website {site} widerspricht: dort steht die Adresse {have}, in der Liste aber keine Domain",
        *_REPAIR_ADDRESS),
    'SITE_UNKNOWN': _entry(
        "no website matches {query}; this project has {sites}", "keine Website zu {query} passt; dieses Projekt hat {sites}",
        "Please name one of these websites", "Bitte nenne eine dieser Websites"),
    'SITE_FOLDER_MISSING': _entry(
        "the website folder {path} does not exist", "der Website-Ordner {path} nicht existiert",
        "Please restore that folder or correct the website list by hand",
        "Bitte stelle diesen Ordner wieder her oder korrigiere die Website-Liste von Hand"),
    'FILE_NOT_REGULAR': _entry(
        "{path} is not an ordinary file", "{path} keine normale Datei ist",
        "Please replace it by an ordinary file yourself", "Bitte ersetze es selbst durch eine normale Datei"),
    'FILE_UNREADABLE': _entry(
        "the file {path} cannot be read safely", "die Datei {path} nicht sicher gelesen werden kann",
        "Please check that it is an ordinary file you may read, without links",
        "Bitte prüfe, dass es eine normale Datei ohne Links ist, die du lesen darfst"),
    'IGNORE_UNSUPPORTED': _entry(
        "a .gitignore file of the project uses the pattern {pattern}, which is not supported",
        "eine .gitignore-Datei des Projekts das Muster {pattern} verwendet, das nicht unterstützt wird",
        "Please write that pattern in a simpler form", "Bitte schreibe dieses Muster einfacher"),
    'IGNORE_LINK': _entry(
        "{path} is a symbolic link", "{path} ein symbolischer Link ist",
        "Please replace it by an ordinary file yourself", "Bitte ersetze ihn selbst durch eine normale Datei"),
    'IGNORE_NOT_UTF8': _entry(
        "{path} is not a text file in UTF-8", "{path} keine Textdatei in UTF-8 ist",
        "Please save that file as UTF-8 text", "Bitte speichere diese Datei als UTF-8-Text"),
    'PATH_NOT_IN_PROJECT': _entry(
        "{path} does not lie inside the project", "{path} nicht im Projekt liegt",
        "Please name a path inside the project folder", "Bitte nenne einen Pfad innerhalb des Projektordners"),
    'SOURCE_TYPE_UNSUPPORTED': _entry(
        "the project contains {path}, which is neither a file, a folder nor a link",
        "das Projekt {path} enthält, das weder Datei noch Ordner noch Link ist",
        "Please move that entry out of the project", "Bitte verschiebe diesen Eintrag aus dem Projekt"),
    'PROJECT_UNREADABLE': _entry(
        "the files of the project {path} cannot be read", "die Dateien des Projekts {path} nicht gelesen werden können",
        "Please check that you may read the whole project folder", "Bitte prüfe, dass du den ganzen Projektordner lesen darfst"),
}

QUESTIONS = {
    'SITE_WHICH': {"en": "Which website do you mean?", "de": "Welche Website meinst du?"},
    'SITE_CONFIRM_LAST_STATUS': {"en": "{site} was used last in this conversation. Is that the website whose preview you want to see the state of?",
                                 "de": "{site} wurde in diesem Gespräch zuletzt verwendet. Willst du den Stand der Vorschau dieser Website sehen?"},
    'SITE_CONFIRM_LAST_STOP': {"en": "{site} was used last in this conversation. Is that the website whose preview should be stopped?",
                               "de": "{site} wurde in diesem Gespräch zuletzt verwendet. Soll die Vorschau dieser Website beendet werden?"},
    'SITE_AMBIGUOUS': {"en": "{query} matches several websites. Which one do you mean?",
                       "de": "{query} passt auf mehrere Websites. Welche meinst du?"},
}

# What was already changed, for failures where the answer is not "nothing". `unsure` comes from the managed layout.
CHANGED = {
    'unsure': {language: LAYOUT[language]['unsure'] for language in LAYOUT},
}


class _Facts(dict):
    def __missing__(self, key):
        return '{' + key + '}'


def message(failure, language, plugin, skill) -> str:
    """The finished two-paragraph message of a failure, for a result field or a stream."""
    return render_failure(CATALOGUE, failure.code, language, plugin, skill, **failure.facts)


def cause(failure, language, plugin=None) -> str:
    """Only the cause clause of a failure, for a result that lists several problems beside its message."""
    entry = CATALOGUE.get(failure.code, CATALOGUE['UNKNOWN'])
    return entry["cause"][pick_language(language)].format_map(_Facts(failure.facts, plugin=plugin or ''))


def question(code, language, facts) -> str:
    return QUESTIONS[code][pick_language(language)].format_map(_Facts(facts))


def changed(key, language, **facts) -> str:
    """The sentence about what was already changed (fact `changed` of a failure)."""
    return CHANGED[key][pick_language(language)].format_map(_Facts(facts))


def run_command(skill, argv, plugin, configure, body, out, err, ask_type=None) -> int:
    """The command frame of every script: messages_base.run with this catalogue. `body(args, language, out)` returns the
    exit status (None = 0), so that a refusal result keeps its status. A question (`ask_type`) is printed as the `ask` JSON
    and ends with status 2."""
    status = []

    def framed(args, language, stream):
        try:
            status.append(body(args, language, stream) or 0)
        except Exception as error:
            if ask_type is None or not isinstance(error, ask_type):
                raise
            stream.write(json.dumps({"ask": question(error.code, language, error.facts), "options": error.options},
                                    indent=2, ensure_ascii=False) + "\n")
            status.append(2)

    failed = messages_base.run(skill, argv, plugin, out, err, configure, framed, CATALOGUE)
    return failed or (status[0] if status else 0)

