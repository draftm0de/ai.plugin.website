---
name: design
description: Develop start page prototypes from a confirmed brief with the person until one is approved. The website itself is not changed.
allowed-tools:
  - 'Bash(python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/gate.py" *)'
  - 'Bash(test -f "${CLAUDE_SKILL_DIR}/../_shared/scripts/gate.py")'
  - 'Bash(python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/flow.py" *)'
  - 'Bash(test -f "${CLAUDE_SKILL_DIR}/../_shared/scripts/flow.py")'
  - 'Bash(python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/messages_base.py" *)'
---

# design (Website plugin)

> **Status (local development).** Prototypes only. This skill never writes into `sites/<id>/`; implementing the approved design is a separate step (see `start`, `references/entry.md`).

> **Script location (binding).** The shared helper is `../_shared/scripts/flow.py` next to the **actually loaded** `SKILL.md` (one level up, folder `_shared/scripts`). Run it with the **website project** as working directory or `--root`. State lives only in that project (`.project/website/<site-id>/`); the plugin folder is read-only.
>
> - **Claude:** the host replaces `${CLAUDE_SKILL_DIR}` with the folder of this `SKILL.md`; use it in double quotes.
> - **Codex:** use the path of the loaded `SKILL.md` that the host gave you and form the absolute path `<folder of that SKILL.md>/../_shared/scripts/flow.py`. Do **not** run `${CLAUDE_SKILL_DIR}` as a shell variable.
> - **No path, no run:** if the path of the loaded `SKILL.md` is not available, stop and say so. Do not search caches or plugin folders, never copy scripts into the website project.
> - **Form of the call:** `python3 -B` with the script path as **one** quoted argument, no `PYTHONPATH`. Check first that the script exists (`test -f "<script path>"`).

## Operator language (first)

Before any question or action, read and follow `../_shared/references/operator-language.md`, then `../_shared/references/style.md`. The language of the **website** is a different setting (brief field `site_language`) and is never derived from the operator language.

## Gate

Before any other step, read and follow `../_shared/flows/gate.md` (Codex: the same call with the absolute script path):

```
python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/gate.py" [site] [--cwd <dir>] [--last <site-id>] [--root <dir>] --skill design --language <operator language>
```

Existence check: `test -f "${CLAUDE_SKILL_DIR}/../_shared/scripts/gate.py"`.

## Read first

`references/design.md`: prototype rules, what counts as a different direction, open facts, the feedback loop, approval wording and staleness.

## Call

```
python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/flow.py" status | design-new | design-register --revision <n> | design-feedback --text "<...>" --skill design --language <operator language>
python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/flow.py" design-approve --revision <n> --variant <V> --statement "<the person's own words>" --skill design --language <operator language>
```
(always with `--site <site>`; `--root <project>` when the working directory is not the project)

A stop of the helper (`state: stop`, or a message on stderr) carries the finished message: write it unchanged; `code` and `detail` are diagnosis (a rejected design names the points to fix in `detail`).

## Steps

1. `status`. Proceed only with `brief.state` = `confirmed`; otherwise say so and name `/website-manager:brief` (Codex `$website-manager:brief`).
2. `design-new` (creates or resumes the next revision folder and returns its path, the website language and the palette). Write at least two clearly different variants `A.html`, `B.html`, ... into that folder (see the reference). Then `design-register --revision <n>`; fix what it reports and register again.
3. Show the comparison page (`design/rNNN/index.html`, see the reference for opening it) and ask which direction the person prefers and what to change.
4. Record the person's feedback with `design-feedback`. A preference such as "B is nicer" is feedback, not an approval. Make the next revision (`design-new`, new files, `design-register`) and show it again. Repeat.
5. When the person approves one concrete layout of the **shown revision** ("Yes, revision 2, variant B, build it"), `design-approve --revision --variant --statement` with their words. Name revision and variant in your question so the answer can refer to them, and say that building it replaces the content of the current start page.
6. After the approval the guided flow implements the approved page without asking the same question again.

## Failures and stops

Read and follow `../_shared/flows/failure.md` (Codex: the same call with the absolute script path). Without a message from a script:

```
python3 -B "${CLAUDE_SKILL_DIR}/../_shared/scripts/messages_base.py" --skill design --language <operator language>
```
