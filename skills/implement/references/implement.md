# implement (reference)

## What is written
Only inside the site folder `sites/<site-id>/`, only through `implement-apply`:
- `src/pages/**/*.astro` (paths of lowercase letters, digits and hyphens), `src/layouts/*.astro`, `src/components/*.astro`, `src/styles/*.css`.
- Pictures and fonts of the approved design are copied by `implement-start` to `public/design/`.
Nothing else: not `package.json`, the Astro configuration, `src/lib/`, rules or scripts. No new dependency.
Every replaced file must be what it was at the start; otherwise nothing is written. The first original of each file is kept under `.drafts/<site-id>/backup/r<revision>/`.

## Existing content comes first
The person's website content outranks the sample text of the design.
- Carry over real texts, names, addresses, contact data, links, legal texts, titles and descriptions of the existing pages into the new design.
- Sample text fills only what has no real content yet. Open facts stay marked as open; never fill them.
- A page or section of the old website that has no place in the design is not dropped silently: name it and ask.
- Keep existing addresses (paths). A page that exists and is not in the plan stays untouched.

## From prototype to website
- `variant_file` is the start page; each entry of `templates` is the design of one kind of page. Write **every** page of the plan: `/` is `src/pages/index.astro`, `/familienrecht/` is `src/pages/familienrecht/index.astro`. Pages of one kind use the same structure with their own content.
- Header, navigation, footer, colours and type live once, in a layout or component, not repeated per page. Relative links between prototype files become the paths of the plan.
- Use the existing layout's duties (title, description, canonical, social and language tags) and the site's rules in `sites/<site-id>/rules/`.
- Pictures and fonts load from `/design/<file>` (the names `implement-start` returned) with the same `alt` texts, demo labels and `@font-face` rules. Give pictures `width` and `height`.
- Keep the note that texts are samples until the person has replaced or confirmed them, the open facts, and the behaviour of the header (`../design/references/rules.md`).
- The prototype has no scripts; add none.
