"""The finished report of an optimize run (R37): what the person reads, built here so that nothing is left out.

It reads the work list and the results this run printed; it writes nothing and judges nothing. The wording is German or
English (like the messages); texts the model drafted itself are shown as stored.
"""
import findings as fx
import website_messages
import worklist as wl

# German for the title and the generic proposal of every criterion; English is the catalogue itself.
GERMAN = {
    "seo.title-missing": ("Seite ohne <title>", "BaseLayout einen eigenen Titel mit 30–60 Zeichen übergeben."),
    "seo.title-too-long": ("Titel ist lang", "Den Titel auf höchstens 60 Zeichen kürzen, Hauptthema zuerst, ohne Sinnverlust."),
    "seo.title-too-short": ("Titel ist sehr kurz", "Den Titel mit zutreffenden Wörtern der Seite auf 30–60 Zeichen erweitern."),
    "seo.description-missing": ("Seite ohne Meta-Beschreibung", "BaseLayout eine eigene Beschreibung mit 120–160 Zeichen übergeben."),
    "seo.description-too-long": ("Meta-Beschreibung ist lang", "Die Beschreibung auf höchstens 160 Zeichen kürzen."),
    "seo.description-too-short": ("Meta-Beschreibung ist kurz", "Als einen konkreten Satz mit 120–160 Zeichen aus Angaben der Seite neu schreiben, ohne Schlagwörter."),
    "seo.canonical-missing": ("Canonical-Link fehlt", "Den Canonical-Link in BaseLayout wiederherstellen."),
    "seo.no-domain": ("keine Domain eingetragen", "Domain festlegen und dann im Projekt und in der Website eintragen lassen."),
    "seo.canonical-without-domain": ("Canonical-Link ohne eingetragene Domain", "Die absolute Adresse entfernen oder die echte Domain eintragen."),
    "seo.canonical-offsite": ("Canonical zeigt auf eine andere Website", "Die Canonical-Adresse auf diese Website richten."),
    "seo.h1-count": ("Seite hat nicht genau eine <h1>", "Genau eine h1 behalten, passend zum Titel."),
    "seo.lang-missing": ("Sprachangabe am <html> fehlt", "Die Sprache am <html> setzen."),
    "seo.viewport-missing": ("Viewport-Angabe fehlt", "Die Viewport-Angabe in BaseLayout wiederherstellen."),
    "seo.open-graph-missing": ("Open-Graph-Angabe fehlt", "Die Open-Graph-Angaben in BaseLayout wiederherstellen."),
    "seo.twitter-card-missing": ("twitter:card fehlt", "Die Angabe twitter:card in BaseLayout wiederherstellen."),
    "seo.image-alt-missing": ("Bild ohne Alternativtext", "Einen beschreibenden Alternativtext ergänzen, bei Schmuckbildern alt=\"\"."),
    "seo.image-size-missing": ("Bild ohne Breite und Höhe", "Breite und Höhe am Bild setzen."),
    "seo.json-ld-invalid": ("JSON-LD ist fehlerhaft", "Die Schreibweise des JSON-LD korrigieren."),
    "seo.duplicate-title-description": ("Titel oder Beschreibung doppelt", "Jeder genannten Seite einen eigenen Titel und eine eigene Beschreibung geben."),
    "seo.site-file-missing": ("benötigte Datei der Website fehlt", "Die Seite wiederherstellen, die die Datei erzeugt."),
    "seo.sitemap-url-without-page": ("Sitemap-Adresse ohne Seite", "Den Eintrag entfernen oder die Seite bauen."),
    "seo.page-not-in-sitemap": ("Seite fehlt in der Sitemap", "Die Seite in src/pages/sitemap.xml.ts ergänzen."),
    "a11y.main-count": ("Seite hat nicht genau ein <main>", "Genau ein <main> verwenden."),
    "a11y.header-missing": ("<header> fehlt", "Den Kopfbereich wiederherstellen."),
    "a11y.footer-missing": ("<footer> fehlt", "Den Fußbereich wiederherstellen."),
    "a11y.nav-label-missing": ("<nav> ohne aria-label", "Der Navigation ein aria-label geben."),
    "a11y.skip-link-missing": ("Sprunglink fehlt", "Den Sprunglink zu #main wiederherstellen."),
    "a11y.main-id-missing": ("<main> ohne id=\"main\"", "id=\"main\" am <main> setzen."),
    "a11y.heading-jump": ("Überschriftenebene wird übersprungen", "Die nächstfolgende Ebene verwenden."),
    "a11y.link-name-missing": ("Link ohne zugänglichen Namen", "Dem Link sichtbaren Text oder ein aria-label geben."),
    "a11y.link-text-vague": ("nichtssagender Linktext", "Einen beschreibenden Linktext verwenden."),
    "a11y.link-text-ambiguous": ("gleicher Linktext, verschiedene Ziele", "Die Linktexte unterscheidbar machen."),
    "a11y.button-name-missing": ("Schaltfläche ohne zugänglichen Namen", "Text oder ein aria-label ergänzen."),
    "a11y.symbol-read-aloud": ("Symbol wird vorgelesen", "Das Symbol mit aria-hidden=\"true\" umschließen."),
    "a11y.image-alt-missing": ("Bild ohne Alternativtext", "Alternativtext ergänzen, bei Schmuckbildern alt=\"\"."),
    "a11y.image-size-missing": ("Bild ohne Breite und Höhe", "Breite und Höhe setzen."),
    "a11y.table-header-missing": ("Tabelle ohne <th>", "Kopfzellen <th> ergänzen."),
    "a11y.form-label-missing": ("Formularfeld ohne Beschriftung", "Dem Feld eine Beschriftung zuordnen."),
    "a11y.status-region-missing": ("filterbare Liste ohne role=\"status\"", "Den Statusbereich ergänzen."),
    "a11y.font-size-absolute": ("Schriftgröße in festen Einheiten", "rem verwenden."),
    "a11y.root-font-size": ("Grundschriftgröße übergeht die Browsereinstellung", "Die feste Grundschriftgröße entfernen."),
    "browser.contrast.low": ("Textkontrast ist zu schwach", "Eine dunklere oder hellere Farbe des Themes verwenden."),
    "browser.keyboard.focus-invisible": ("Tastaturfokus ist nicht sichtbar", "Dem Element einen sichtbaren Fokusstil geben."),
    "browser.keyboard.unreachable": ("mit der Tastatur nicht erreichbar", "Einen echten Link oder Button verwenden oder entfernen, was die Tab-Folge verhindert."),
    "browser.keyboard.order-forced": ("Tab-Reihenfolge ist erzwungen", "Den positiven tabindex entfernen und die Reihenfolge im Markup ordnen."),
    "browser.zoom.sideways-scroll": ("Seite scrollt bei 200 % seitwärts", "Das breite Element umbrechen oder schrumpfen lassen."),
    "browser.zoom.text-clipped": ("Text wird bei 200 % abgeschnitten", "Die feste Größe entfernen, die den Text abschneidet."),
    "browser.screenreader.name-missing": ("Bedienelement ohne Namen", "Sichtbaren Text oder eine Beschriftung ergänzen."),
    "browser.screenreader.hidden-focusable": ("per Tastatur erreichbar, aber für Screenreader versteckt", "aria-hidden entfernen oder das Element aus der Tab-Folge nehmen."),
}
GERMAN_UNCLASSIFIED = ("Meldung der Prüfung ist nicht zugeordnet", "Die Meldung ansehen und von Hand entscheiden.")

# The manual points, in the order of audit.MANUAL.
GERMAN_MANUAL = (
    "Kontrast von Text auf Bildern und Verläufen", "ob sich Tastaturbedienung und Zoom auch für einen Menschen gut anfühlen",
    "Vorlesen der Seite durch einen Screenreader", "ob alle Aussagen auf der Seite stimmen", "Alternativtext großer Titelbilder",
    "Rechtsseiten (Impressum, Datenschutz): nur der Inhaber",
    "Weiterleitungen, HTTPS, Kopfzeilen und 404-Status am echten Server (hier nicht getestet)", "Search Console, Bing Webmaster und DNS",
)

TEXT = {
    "en": {
        "head": "**Check of {site}: {status}**", "columns": "| ID | Where | Finding | Proposal | Priority | State |", "none": "No open findings.",
        "whole": "whole site", "new": "new", "open": "open", "approved": "approved, not yet done", "deferred": "deferred", "file": "file: {files}",
        "judgement": "editorial", "rejected": "Rejected earlier: {n} (listed on request).", "done": "Done in this run:", "nothing_done": "Nothing was done in this run.",
        "claims": "Statements for you to confirm:", "no_browser": "The browser checks did not run in this call.", "manual": "Only you can check:",
        "status": {"clean": "no errors", "clean-with-warnings": "notes, no errors", "errors": "errors", "incomplete": "incomplete, not passed",
                   "readonly-violated": "not valid, project files changed during the run", None: "no run yet"},
        "level": {"high": "high", "medium": "medium", "low": "low"},
    },
    "de": {
        "head": "**Prüfung von {site}: {status}**", "columns": "| ID | Wo | Befund | Vorschlag | Priorität | Stand |", "none": "Keine offenen Befunde.",
        "whole": "ganze Website", "new": "neu", "open": "offen", "approved": "freigegeben, noch nicht erledigt", "deferred": "zurückgestellt", "file": "Datei: {files}",
        "judgement": "redaktionell", "rejected": "Früher abgelehnt: {n} (Liste auf Wunsch).", "done": "In diesem Lauf erledigt:", "nothing_done": "In diesem Lauf wurde nichts erledigt.",
        "claims": "Aussagen, die du bestätigen sollst:", "no_browser": "Die Browserprüfungen sind in diesem Aufruf nicht gelaufen.", "manual": "Das kannst nur du prüfen:",
        "status": {"clean": "keine Fehler", "clean-with-warnings": "Hinweise, keine Fehler", "errors": "Fehler", "incomplete": "unvollständig, nicht bestanden",
                   "readonly-violated": "nicht gültig, Projektdateien haben sich während des Laufs geändert", None: "noch kein Lauf"},
        "level": {"high": "hoch", "medium": "mittel", "low": "niedrig"},
    },
}


def _cell(text) -> str:
    return " ".join(str(text).split()).replace("|", "\\|").replace("<", "&lt;")


def _wording(f: dict, language: str):
    """(title, generic proposal) of a script finding in the report language."""
    entry = fx.catalog_entry(f["criterion"])
    if language == "de":
        return GERMAN.get(f["criterion"], GERMAN_UNCLASSIFIED)
    return entry[0], entry[5]


def _row(f: dict, language: str, new: set) -> str:
    t = TEXT[language]
    title, proposal = f["title"], f["proposal"]
    summary = proposal["summary"]
    if f["family"] != "editorial":
        title, generic = _wording(f, language)
        if summary == fx.catalog_entry(f["criterion"])[5]:
            summary = generic
    else:
        title = f"{title} ({t['judgement']})"
    if f["family"] == "browser" and f["detail"]:
        title = f"{title} ({f['detail']})"
    if proposal.get("proposed"):
        summary = f"{summary} → „{proposal['proposed']}“"
    files = sorted({e["file"] for e in proposal["edits"]})
    if files:
        summary = f"{summary} ({t['file'].format(files=', '.join(files))})"
    where = t["whole"] if f["location"] == fx.GLOBAL else f["location"]
    state = t[f["status"]] if f["status"] in ("approved", "deferred") else t["new"] if f["id"] in new else t["open"]
    level = f["priority"]["level"]
    return "| " + " | ".join(_cell(v) for v in (f["id"], where, title, summary, t["level"].get(level, level), state)) + " |"


def render(language: str, state: dict, runs: list, browser_run, plugin: str) -> str:
    """`runs`: the audit or apply results of this call; `browser_run`: the result of `audit.py browser`, or None."""
    code = website_messages.pick_language(language)
    t = TEXT[code]
    everything = [*runs, *([browser_run] if browser_run else [])]
    new = {f["id"] for run in everything for f in run.get("new", [])}
    findings = sorted(state["findings"], key=lambda f: f["id"])
    shown = [f for f in findings if f["status"] != "wont-do"]
    status = (state["last_run"] or {}).get("status")
    blocks = [t["head"].format(site=state["site"], status=t["status"].get(status, status))]
    blocks.append("\n".join([t["columns"], "|---|---|---|---|---|---|", *(_row(f, code, new) for f in shown)]) if shown else t["none"])
    rejected = len(findings) - len(shown)
    if rejected:
        blocks.append(t["rejected"].format(n=rejected))
    still = {f["id"] for f in findings}
    done = {}
    for run in everything:
        for f in run.get("done", []):
            if f["id"] not in still:
                done[f["id"]] = f
    lines = []
    for fid, f in sorted(done.items()):
        where = t["whole"] if f["location"] == fx.GLOBAL else f["location"]
        lines.append(f"- {fid} ({where}): {done_title(f, code)}")
    blocks.append("\n".join([t["done"], *lines]) if lines else t["nothing_done"])
    claims = state.get("claims", [])
    if claims:
        blocks.append("\n".join([t["claims"], *(f"- {c['id']} ({c['location']}): „{c['text']}“" for c in claims)]))
    blocks.append(browser_run["summary"] if browser_run else t["no_browser"])
    manual = GERMAN_MANUAL if code == "de" else [m for run in runs for m in run.get("manual_checks", [])]
    manual = list(dict.fromkeys(manual))
    if manual:
        blocks.append("\n".join([t["manual"], *(f"- {m}" for m in manual)]))
    if not browser_run or "on_request" in browser_run:
        blocks.append(website_messages.screenreader_hint(language, plugin, state["site"]))
    return "\n\n".join(blocks)


def done_title(f: dict, language: str) -> str:
    """The title of a finished finding in the report language."""
    return f["title"] if f["family"] == "editorial" else _wording(f, language)[0]
