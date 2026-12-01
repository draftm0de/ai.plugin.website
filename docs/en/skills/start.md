# :start

[Deutsch](../../de/skills/start.md) | **English**

[Home](../../../README.en.md) · [Installation](../installation.md) · [Skills](../skills.md) · [Concepts](../concepts.md) · [Development](../development.md) · [Shared files](../files.md)

## Description

The guided entry: it tells you where your website project stands and leads you to the next step. This gets you from “I need a website” to an implemented start page without knowing the single skills. Publishing is not available.

## Workflow

Call: `/website-manager:start` (Codex: `$website-manager:start`).

1. The assistant reads the state of your project without changing anything. An existing, unknown or contradictory project is never treated as an empty one.
2. It says in one or two sentences where the project stands and what comes next.
3. It carries out that step: [`setup`](setup.md), [`brief`](brief.md), [`design`](design.md), then implementing the approved start page and the checks.
4. It takes over what your first request said (site name, domain, business type, place, language) and does not ask again. It never invents a domain.
5. A later call goes on where the project stands. Nothing finished is repeated.

### States it tells apart

| Area | Possible states |
|---|---|
| Setup | missing, complete, contradictory |
| Brief | missing, in progress, confirmed |
| Design | missing, variants exist, being revised, approved, outdated |
| Implementation | missing, started, done, outdated, changed by you |
| Technical and visual check | open, passed, failed (valid only for the current content of the start page) |

It reports contradictions and damaged data and does not repair them. If you changed the start page yourself after the approval, it does not overwrite it but asks once whether your version is the new starting point.

### Earlier folders

While the earlier folder `.project/website/` exists, `start`, `setup`, `preview`, `review` and the skills with a check before their work (`brief`, `design`, `edit`) stop with a message. While `.project/sites/<site-id>/design/` exists, those skills and `start` stop. They read, write and move nothing in it; you move it yourself (drafts belong in `.drafts/<site-id>/designs/`, everything else in `.project/sites/<site-id>/`).

### Implementing the approved start page

Your approval in [`design`](design.md) is the order; it does not ask again. It translates the approved prototype into `src/pages/index.astro`, with the protections of [`edit`](edit.md), and copies its pictures and fonts to `public/design/` of the website. Open facts stay marked as open, sample texts of the draft as sample text. The visual check counts as passed only if the page was really looked at.

### Starting with a sentence

Calling the skill by name is the reliable way. Whether your host starts it from a sentence such as “Create a website for me” is not evidenced (NOT RUN). A single word is not guaranteed to start it.

## Example

Invented example, not a recorded run:

> **You:** `/website-manager:start` Create a website for demo.example for a fictional physiotherapy practice in Vienna.
>
> **Assistant:** There is no website in this project yet. I will create the site first, then we agree on the content. Should the pages be in German?

## Reads and writes

- **Reads:** the manifest `.project/specs/website.json`, the selected site and the flow state under `.project/sites/<site-id>/`. The status query itself writes nothing.
- **Writes:** the flow state under `.project/sites/<site-id>/`; when implementing, `src/pages/index.astro` (as [`edit`](edit.md) does). Everything else is written by the skill it calls. When implementing, also new pictures and fonts under `public/design/` of the website.
- **On first use:** the language it talks to you in, in `.project/operator.json`. That is not the language of the website.
