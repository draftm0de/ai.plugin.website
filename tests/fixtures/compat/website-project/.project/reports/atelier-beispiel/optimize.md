# Optimize work list: atelier-beispiel

<!-- website-manager-optimize:worklist v1 - generated file. Change decisions with `audit.py decide`, not by editing this text; a hand edit makes the next run stop. -->

This is the one authoritative status source for `/website-manager:optimize` on this site. Snapshots of single runs are in [optimize/](optimize/) and never change.
Decision status: `proposed` (open), `approved` (this proposal is released for implementation), `deferred`, `wont-do`. Done is a recorded result of a passed recheck, not a decision.

Last run: 2026-11-27T11:01:40+01:00 - result `errors` - report [optimize/20261127-110140.md](optimize/20261127-110140.md) - checks: a11y: complete (exit 1); seo: complete (exit 0)

## Open work (proposed, approved)

### A11Y-001 - vague link text (technical error) - proposed
- Criterion: `a11y.link-text-vague` - rule: accessibility.md (file: sites/atelier-beispiel/rules/accessibility.md)
- Location: URL `/`; source file(s): `sites/atelier-beispiel/src/pages/index.astro`; detail `mehr|#kurse`
- Evidence: `vague link text "mehr" (href=#kurse)`
- Why an improvement may be worthwhile: Links must make sense out of context.
- Proposal (rule): Use descriptive link text.
- Priority: high - check error
- Method: output of a11y-check.mjs (npm run a11y:check), evaluated by the optimize adapter; exit code taken from the process
- Limits: Static HTML/CSS check only. Contrast, keyboard path, focus, zoom/reflow and screen-reader output need a manual check.
- First found: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md)); last checked: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md))
- Reports: [optimize/20261127-110140.md](optimize/20261127-110140.md)
- Decision log:
  - 2026-11-27T11:01:40+01:00: proposed - first found

### SEO-001 - meta description is short (warning) - approved
- Criterion: `seo.description-too-short` - rule: seo.md section 2 (120-160) (file: sites/atelier-beispiel/rules/seo.md)
- Location: URL `/`; source file(s): `sites/atelier-beispiel/src/pages/index.astro`
- Evidence: `description is short (48, aim for 120 to 160)`
- Why an improvement may be worthwhile: seo.md asks for 120-160 characters; a very short description gives people little reason to open the page. The length is a guideline, not a reason to pad.
- Proposal (draft): Beschreibung aus vorhandenen Fakten ausformulieren
  - current: `Mit den Händen zur Ruhe kommen`
  - proposed: `Töpferkurse und offene Werkstatt für Erwachsene, die in ruhiger Umgebung mit den Händen arbeiten und Neues ausprobieren möchten.`
- Priority: medium - warning; the page is indexable and the description is the snippet candidate
- Method: output of seo-check.mjs (npm run seo:check), evaluated by the optimize adapter; exit code taken from the process
- Limits: Static check of the built HTML in dist/. Lengths are heuristics (script thresholds are looser than the seo.md bands). No live server, redirect, ranking or snippet claim.
- First found: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md)); last checked: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md))
- Reports: [optimize/20261127-110140.md](optimize/20261127-110140.md)
- Decision log:
  - 2026-11-27T11:01:40+01:00: proposed - first found
  - 2026-11-27T11:01:40+01:00: proposed - proposal updated
  - 2026-11-27T11:01:40+01:00: approved - decision recorded

## Deferred and rejected (decisions kept)

### ED-001 - Kursablauf fehlt (editorial suggestion) - deferred
- Criterion: `editorial.course-details` - rule: editorial judgement (no rule file)
- Location: URL `/`; source file(s): `sites/atelier-beispiel/src/pages/index.astro`
- Evidence: `Die Startseite beschreibt keinen Kursablauf.`
- Why an improvement may be worthwhile: Neue Interessierte wissen nicht, was sie erwartet.
- Proposal (rule): Kurzen Abschnitt zum Ablauf ergänzen, Angaben vorher erfragen
- Priority: low - editorial
- Method: reviewer judgement; not a machine check
- Limits: Editorial judgement supplied by the reviewer, not a machine check. Only the property named in `verify` (source text) can be confirmed locally.
- First found: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md)); last checked: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md))
- Reports: [optimize/20261127-110140.md](optimize/20261127-110140.md)
- Decision log:
  - 2026-11-27T11:01:40+01:00: proposed - first found
  - 2026-11-27T11:01:40+01:00: deferred - Erst wenn der Ablauf feststeht. - reason: Erst wenn der Ablauf feststeht.

### SEO-002 - title is very short (warning) - wont-do
- Criterion: `seo.title-too-short` - rule: seo.md section 2 (30-60 characters) (file: sites/atelier-beispiel/rules/seo.md)
- Location: URL `/`; source file(s): `sites/atelier-beispiel/src/pages/index.astro`
- Evidence: `title is very short (16 chars)`
- Why an improvement may be worthwhile: A very short title says little about the page.
- Proposal (rule): Extend the title to a descriptive 30-60 characters using words that are already true for the page.
- Priority: low - warning only
- Method: output of seo-check.mjs (npm run seo:check), evaluated by the optimize adapter; exit code taken from the process
- Limits: Static check of the built HTML in dist/. Lengths are heuristics (script thresholds are looser than the seo.md bands). No live server, redirect, ranking or snippet claim.
- First found: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md)); last checked: 2026-11-27T11:01:40+01:00 ([optimize/20261127-110140.md](optimize/20261127-110140.md))
- Reports: [optimize/20261127-110140.md](optimize/20261127-110140.md)
- Decision log:
  - 2026-11-27T11:01:40+01:00: proposed - first found
  - 2026-11-27T11:01:40+01:00: wont-do - Der kurze Titel ist so gewollt. - reason: Der kurze Titel ist so gewollt.

## Done (history with implementation and check evidence)

None.

## Machine-readable state

Generated copy of everything above. Do not edit.

<!-- website-manager-optimize:state sha256=1748d71110f34df5f4f64a22996480aadff4ac9ed0c1b0973d84372d1c544f2a -->
```json
{
 "counters": {
  "A11Y": 1,
  "ED": 1,
  "SEO": 2
 },
 "created": "2026-11-27T11:01:40+01:00",
 "findings": [
  {
   "applied": null,
   "approved_basis": "8d64fe9b176aa846af82e9bec016bfb51c2b0f6ba4afe66469a2d3ec0e3b6856",
   "attention": null,
   "class": "warning",
   "criterion": "seo.description-too-short",
   "decision_log": [
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "first found",
     "report": "optimize/20261127-110140.md",
     "status": "proposed"
    },
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "proposal updated",
     "status": "proposed"
    },
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "decision recorded",
     "status": "approved"
    }
   ],
   "detail": "",
   "evidence": {
    "message": "description is short (48, aim for 120 to 160)",
    "occurrences": 1
   },
   "family": "seo",
   "first_found": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "id": "SEO-001",
   "key": "seo.description-too-short|/|",
   "last_checked": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "limits": "Static check of the built HTML in dist/. Lengths are heuristics (script thresholds are looser than the seo.md bands). No live server, redirect, ranking or snippet claim.",
   "location": "/",
   "method": "output of seo-check.mjs (npm run seo:check), evaluated by the optimize adapter; exit code taken from the process",
   "not_observed": false,
   "notes": [],
   "priority": {
    "level": "medium",
    "reason": "warning; the page is indexable and the description is the snippet candidate"
   },
   "proposal": {
    "current": "Mit den Händen zur Ruhe kommen",
    "edits": [],
    "kind": "draft",
    "limits": null,
    "proposed": "Töpferkurse und offene Werkstatt für Erwachsene, die in ruhiger Umgebung mit den Händen arbeiten und Neues ausprobieren möchten.",
    "source": null,
    "summary": "Beschreibung aus vorhandenen Fakten ausformulieren",
    "verify": null
   },
   "reappeared": 0,
   "reports": [
    "optimize/20261127-110140.md"
   ],
   "resolution": null,
   "resolved_before": [],
   "rule": "seo.md section 2 (120-160) (file: sites/atelier-beispiel/rules/seo.md)",
   "source_files": [
    "sites/atelier-beispiel/src/pages/index.astro"
   ],
   "status": "approved",
   "title": "meta description is short",
   "why": "seo.md asks for 120-160 characters; a very short description gives people little reason to open the page. The length is a guideline, not a reason to pad."
  },
  {
   "applied": null,
   "approved_basis": null,
   "attention": null,
   "class": "warning",
   "criterion": "seo.title-too-short",
   "decision_log": [
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "first found",
     "report": "optimize/20261127-110140.md",
     "status": "proposed"
    },
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "Der kurze Titel ist so gewollt.",
     "reason": "Der kurze Titel ist so gewollt.",
     "status": "wont-do"
    }
   ],
   "detail": "",
   "evidence": {
    "message": "title is very short (16 chars)",
    "occurrences": 1
   },
   "family": "seo",
   "first_found": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "id": "SEO-002",
   "key": "seo.title-too-short|/|",
   "last_checked": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "limits": "Static check of the built HTML in dist/. Lengths are heuristics (script thresholds are looser than the seo.md bands). No live server, redirect, ranking or snippet claim.",
   "location": "/",
   "method": "output of seo-check.mjs (npm run seo:check), evaluated by the optimize adapter; exit code taken from the process",
   "not_observed": false,
   "notes": [],
   "priority": {
    "level": "low",
    "reason": "warning only"
   },
   "proposal": {
    "current": null,
    "edits": [],
    "kind": "rule",
    "limits": null,
    "proposed": null,
    "source": null,
    "summary": "Extend the title to a descriptive 30-60 characters using words that are already true for the page.",
    "verify": null
   },
   "reappeared": 0,
   "reports": [
    "optimize/20261127-110140.md"
   ],
   "resolution": null,
   "resolved_before": [],
   "rule": "seo.md section 2 (30-60 characters) (file: sites/atelier-beispiel/rules/seo.md)",
   "source_files": [
    "sites/atelier-beispiel/src/pages/index.astro"
   ],
   "status": "wont-do",
   "title": "title is very short",
   "why": "A very short title says little about the page."
  },
  {
   "applied": null,
   "approved_basis": null,
   "attention": null,
   "class": "technical-error",
   "criterion": "a11y.link-text-vague",
   "decision_log": [
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "first found",
     "report": "optimize/20261127-110140.md",
     "status": "proposed"
    }
   ],
   "detail": "mehr|#kurse",
   "evidence": {
    "message": "vague link text \"mehr\" (href=#kurse)",
    "occurrences": 1
   },
   "family": "a11y",
   "first_found": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "id": "A11Y-001",
   "key": "a11y.link-text-vague|/|mehr|#kurse",
   "last_checked": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "limits": "Static HTML/CSS check only. Contrast, keyboard path, focus, zoom/reflow and screen-reader output need a manual check.",
   "location": "/",
   "method": "output of a11y-check.mjs (npm run a11y:check), evaluated by the optimize adapter; exit code taken from the process",
   "not_observed": false,
   "notes": [],
   "priority": {
    "level": "high",
    "reason": "check error"
   },
   "proposal": {
    "current": null,
    "edits": [],
    "kind": "rule",
    "limits": null,
    "proposed": null,
    "source": null,
    "summary": "Use descriptive link text.",
    "verify": null
   },
   "reappeared": 0,
   "reports": [
    "optimize/20261127-110140.md"
   ],
   "resolution": null,
   "resolved_before": [],
   "rule": "accessibility.md (file: sites/atelier-beispiel/rules/accessibility.md)",
   "source_files": [
    "sites/atelier-beispiel/src/pages/index.astro"
   ],
   "status": "proposed",
   "title": "vague link text",
   "why": "Links must make sense out of context."
  },
  {
   "applied": null,
   "approved_basis": null,
   "attention": null,
   "class": "editorial-suggestion",
   "criterion": "editorial.course-details",
   "decision_log": [
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "first found",
     "report": "optimize/20261127-110140.md",
     "status": "proposed"
    },
    {
     "at": "2026-11-27T11:01:40+01:00",
     "note": "Erst wenn der Ablauf feststeht.",
     "reason": "Erst wenn der Ablauf feststeht.",
     "status": "deferred"
    }
   ],
   "detail": "",
   "evidence": {
    "message": "Die Startseite beschreibt keinen Kursablauf.",
    "occurrences": 1
   },
   "family": "editorial",
   "first_found": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "id": "ED-001",
   "key": "editorial.course-details|/|",
   "last_checked": {
    "at": "2026-11-27T11:01:40+01:00",
    "report": "optimize/20261127-110140.md"
   },
   "limits": "Editorial judgement supplied by the reviewer, not a machine check. Only the property named in `verify` (source text) can be confirmed locally.",
   "location": "/",
   "method": "reviewer judgement; not a machine check",
   "not_observed": false,
   "notes": [],
   "priority": {
    "level": "low",
    "reason": "editorial"
   },
   "proposal": {
    "current": null,
    "edits": [],
    "kind": "rule",
    "limits": null,
    "proposed": null,
    "source": null,
    "summary": "Kurzen Abschnitt zum Ablauf ergänzen, Angaben vorher erfragen",
    "verify": null
   },
   "reappeared": 0,
   "reports": [
    "optimize/20261127-110140.md"
   ],
   "resolution": null,
   "resolved_before": [],
   "rule": "editorial judgement (no rule file)",
   "source_files": [
    "sites/atelier-beispiel/src/pages/index.astro"
   ],
   "status": "deferred",
   "title": "Kursablauf fehlt",
   "why": "Neue Interessierte wissen nicht, was sie erwartet."
  }
 ],
 "format": "website-manager-optimize-worklist",
 "last_run": {
  "at": "2026-11-27T11:01:40+01:00",
  "changes": {
   "new": [
    "SEO-001",
    "SEO-002",
    "A11Y-001",
    "ED-001"
   ]
  },
  "families": {
   "a11y": {
    "complete": true,
    "exit": 1
   },
   "seo": {
    "complete": true,
    "exit": 0
   }
  },
  "report": "optimize/20261127-110140.md",
  "status": "errors"
 },
 "rev": 5,
 "site": "atelier-beispiel",
 "updated": "2026-11-27T11:01:40+01:00",
 "version": 1
}
```
<!-- /website-manager-optimize:state -->
