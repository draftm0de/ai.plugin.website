---
name: publish
description: Explains that publishing a website is not available. This skill never starts a release and never reports publishing as possible, prepared or done.
---

# publish (Website plugin)

> **Status (local development): publishing is not available.** There is no script, remote query, preflight or workflow file behind this skill. What is missing: a central reusable workflow, a server-side deployment protocol and the workflow call that each site would need. Only the shared operator-language gate needs the selected project and its preference helper. The publishing placeholder needs no website manifest or publishing runtime.

## Operator language (first)

Before any question or action, read and follow `../_shared/references/operator-language.md`, then `../_shared/references/style.md`.

## What this skill does

1. Say plainly that publishing is **not available**. Never say a publication is possible, prepared or done.
2. Say in general terms what is missing (above).
3. For a local quality check of a site point to the `review` skill, `/website-manager:review` (Codex `$website-manager:review`) (build, SEO and accessibility audit). That is not a publishing check and says nothing about whether a site could be published.

A failure of the language gate: write its message unchanged and stop.

## What it must not do

- Do not deploy, push, commit, trigger a workflow or query a remote or the network.
- Except for the shared operator-language gate, do not run any script, check for any file or read the website project or its manifest.
- Do not invent workflow names, SHAs, hosts, secrets or variables.
- Do not create a workflow file or any other file except the explicitly selected operator preference.
