# Repository architecture / Repository-Struktur

- `SCOPE.md`: confirmed goals, non-goals and acceptance criteria; draft until agreed.
- `skills/<name>/SKILL.md`: public skill entry points for plugins.
- `skills/<name>/scripts/`: distributed runtime; no imports from a developer checkout.
- `skills/_shared/`: optional shared runtime/rules, no extra SKILL.md.
- `scripts/`: development, validation and distribution helpers only.
- `tests/unit/`, `tests/integration/`, `tests/contracts/`: deterministic tests.
- `tests/behavior/`, `tests/native/`: explicitly started tests only, with a model or with real external tools.
- `tests/fixtures/`, `tests/support/`: fictional data and shared helpers.
- `docs/`: maintained documentation. Do not duplicate authoritative product facts.
- `.local/marketplace.json`: ignored machine-local associations, never committed.

Plugin repositories have plugin.json and derived host manifests, never marketplace
catalogs. Marketplace repositories have marketplace.json and derived host catalogs,
never new embedded plugins. GitHub repository creation is outside these tools.

Root scripts are not shipped runtime. Keep runtime dependencies inside the plugin
payload. Do not store user state in the installed plugin. Use only needed directories.
Before claiming completion, compare implementation against each confirmed requirement
and distinguish missing evidence from verified contradictions. Files existing and
structural checks passing do not prove domain behavior or host acceptance.

Die Struktur ist eine Entwicklungsregel, keine Garantie für LLM-Verhalten. Das
bestätigte Zielbild bleibt maßgeblich. Fehlende Belege und tatsächliche Widersprüche
getrennt berichten; fachliche Erfüllung braucht Source-Review und passende Tests.

## Website plugin / Website-Plugin

- State of website projects (`.project/`, `sites/`, `.claude/launch.json`) belongs to the user's project and is written only by the skill named for it; process state and backups live outside the repository and outside the installed plugin.


The cross-skill communication preference lives in the selected website project's
`.project/operator.json`, separate from its website manifest. The shared
`operator_language.py` owns only that versioned file; installed plugin files and
website/content/documentation language settings are never changed by it.

Local website operations use the explicitly selected project folder, not Git discovery.
`site_common/project_files.py` owns project-local ignore evaluation and safe source
snapshots. Git is not required or queried. `.gitignore` remains project configuration
for generated output. Private files and ignored directories are not snapshot inputs.

The guided flow keeps its own versioned state per site in the selected project:
`.project/website/<site-id>/` (flow record, brief, design revisions). `skills/_shared/scripts/site_common/flowstate.py`
owns it and `skills/_shared/scripts/flow.py` is its only command line; the skills `plugin-website`, `brief` and
`design` are instructions around that helper. Prototypes live outside `sites/`. The manifest is version 2 (`name` = site ID,
optional `domain`); `site_common/consistency.py` checks it against the domain-dependent configuration by text only.
The plugin has eight skills; `_shared` has no `SKILL.md`.

Der geführte Ablauf hat einen eigenen versionierten Zustand je Site unter `.project/website/<site-id>/`; Prototypen liegen
außerhalb von `sites/`. Das Manifest ist Version 2 (`name` = Site-ID, optionale `domain`). Das Plugin hat acht Skills.

## Prerequisites / Voraussetzungen

Runtime of the skills, in addition to `docs/prerequisites.md` (managed by the plugin manager):

- Python 3.10 or newer, standard library only.
- Node 22.23.4 or newer and npm for the build and checks of a site. The person installs the dependencies in the site
  folder (`npm install` or `npm ci`). `preview`, `optimize` and `edit` never install; `setup verify` and `--build` run the
  install the site declares only on explicit order. No skill installs tools.
- `ps` and `lsof` for `preview` (proof of ownership); without them `preview` starts and signals nothing.
- No Git for local website work: no repository, commit or remote.
- A browser tool of the host is optional for the visual check; without an actual view the check stays open.

Laufzeit der Skills, zusätzlich zu `docs/prerequisites.md`:

- Python 3.10 oder neuer, nur Standardbibliothek.
- Node 22.23.4 oder neuer und npm für Build und Prüfungen einer Site. Die Abhängigkeiten installiert die Person im
  Site-Ordner selbst (`npm install` bzw. `npm ci`). `preview`, `optimize` und `edit` installieren nie; `setup verify` und
  `--build` führen die in der Site deklarierte Installation nur auf ausdrücklichen Auftrag aus. Kein Skill installiert Werkzeuge.
- `ps` und `lsof` für `preview` (Besitznachweis); fehlen sie, startet und signalisiert `preview` nichts.
- Kein Git für lokale Website-Arbeit: weder Repository noch Commit oder Remote.
- Ein Browserwerkzeug des Hosts ist für die Sichtprüfung optional; ohne tatsächliche Ansicht bleibt sie offen.
