# :design

**Deutsch** | [English](../../en/skills/design.md)

[Start](../../../README.md) · [Installation](../installation.md) · [Skills](../skills.md) · [Begriffe](../concepts.md) · [Entwicklung](../development.md) · [Gemeinsame Dateien](../files.md)

## Beschreibung

Entwickelt aus dem bestätigten Briefing Prototypen der Startseite und verbessert sie mit deinem Feedback, bis du einen freigibst. Du siehst Richtungen nebeneinander, ohne dass sich deine Website ändert.

## Ablauf

Aufruf: `/website-manager:design` (Codex: `$website-manager:design`). Voraussetzung sind eine fertig eingerichtete Site und ein bestätigtes Briefing ([`brief`](brief.md)).

1. Der Assistent legt eine neue Revision an und schreibt mindestens zwei deutlich verschiedene Varianten (`A.html`, `B.html`, …).
2. Er zeigt dir eine Vergleichsseite mit den Varianten nebeneinander und fragt, welche Richtung dir gefällt und was sich ändern soll.
3. Aus deinem Feedback entsteht eine neue Revision. Das wiederholt sich.
4. Gibst du ein konkretes Layout der gezeigten Revision frei („Ja, Revision 2, Variante B bauen“), speichert er die Freigabe. Er sagt vorher, dass der Bau den Inhalt der jetzigen Startseite ersetzt.
5. Die Umsetzung macht [`start`](start.md), ohne noch einmal zu fragen.

### Was eine Variante sein muss

- Eine vollständige Startseite in einer HTML-Datei in der Sprache der Website, mit der bestätigten Hauptfarbe und genau einer Hauptüberschrift.
- Deutlich anderer Aufbau als die anderen Varianten. Ein Farbwechsel ist keine zweite Richtung.
- Echte Textentwürfe, kein Blindtext.
- Keine erfundenen Fakten. Preise, Zahlen, Jahre oder Auszeichnungen stehen nur als gekennzeichnete offene Angaben da. Diese Prüfung findet Muster und beweist nicht, dass nichts erfunden ist.

„Variante B gefällt mir besser“ ist Feedback, keine Freigabe. Eine neuere Revision macht eine ältere Freigabe veraltet.

### Ansehen

Öffne `index.html` im Revisionsordner. Wenn dein Host keine lokalen Dateien öffnet, kann der Assistent den Ordner lokal auf `127.0.0.1` bereitstellen. Prototypen enthalten keine Skripte, keine externen Dateien und keine Web-Schriften.

## Beispiel

Erfundenes Beispiel, kein aufgezeichneter Lauf:

> **Du:** `/website-manager:design` Zeig mir Entwürfe für die Startseite von demo.example.
>
> **Assistent:** Ich habe zwei Richtungen: A mit großem Einstiegsbild, B mit Leistungsliste. Welche gefällt dir eher, und was würdest du ändern?

## Liest und schreibt

- **Liest:** das bestätigte Briefing und den Ablaufstand.
- **Schreibt:** `.project/website/<site-id>/design/rNNN/` (Varianten, Vergleichsseite, Prüfwerte, Feedback) und `flow.json`. Registrierte Revisionen bleiben unverändert. Unter `sites/` wird nichts geschrieben.
- **Beim ersten Mal:** deine Bedienersprache in `.project/operator.json`.
