# :design

[Deutsch](../../de/skills/design.md) | **English**

[Home](../../../README.en.md) · [Installation](../installation.md) · [Skills](../skills.md) · [Concepts](../concepts.md) · [Development](../development.md) · [Shared files](../files.md)

## Description

Develops start page prototypes from the confirmed brief and improves them with your feedback until you approve one. You see directions side by side while your website does not change.

## Workflow

Call: `/website-manager:design` (Codex: `$website-manager:design`). It needs a fully set-up site and a confirmed brief ([`brief`](brief.md)).

1. The assistant creates a new revision and writes at least two clearly different variants (`A.html`, `B.html`, …).
2. It shows you a comparison page with the variants side by side and asks which direction you like and what should change.
3. Your feedback leads to a new revision. This repeats.
4. When you approve one concrete layout of the shown revision (“Yes, revision 2, variant B, build it”), it saves the approval. It says beforehand that building replaces the content of the current start page.
5. [`start`](start.md) implements it without asking again.

### What a variant must be

- A complete start page in one HTML file in the language of the website, with the confirmed primary colour and exactly one main heading.
- A clearly different structure from the other variants. A colour change is not a second direction.
- Real draft texts, no filler text.
- No invented facts. Prices, numbers, years or awards appear only as marked open items. This check looks for patterns and does not prove that nothing was invented.

“I like variant B better” is feedback, not an approval. A newer revision makes an older approval outdated.

### Viewing

Open `index.html` in the revision folder. If your host does not open local files, the assistant can serve the folder locally on `127.0.0.1`. Prototypes contain no scripts, external files or web fonts.

## Example

Invented example, not a recorded run:

> **You:** `/website-manager:design` Show me drafts for the start page of demo.example.
>
> **Assistant:** I have two directions: A with a large opening image, B with a list of services. Which do you prefer, and what would you change?

## Reads and writes

- **Reads:** the confirmed brief and the flow state.
- **Writes:** `.project/website/<site-id>/design/rNNN/` (variants, comparison page, checksums, feedback) and `flow.json`. Registered revisions stay unchanged. Nothing is written under `sites/`.
- **On first use:** your operator language in `.project/operator.json`.
