# design: rules and self-review

## Rules every draft follows
The goal is a page that looks made for this website, not a generic template.
- **One strong entry.** The first screen says what is offered and what to do, with a large headline and one clear action. Where the website lives from people, rooms or products, the first screen carries a large photo (`images.md`), preferably across the whole width with the headline on a darkened or calm area. No drawn figures, silhouettes or icon placeholders.
- **Clear type hierarchy.** Headlines much larger than the body text (for example `clamp(2.5rem, 6vw, 5rem)`), tight line height for headlines, 1.5 to 1.7 for text, at most about 70 characters per line. Two type families at most: the shipped fonts or system fonts. Shipped: `archivo` (strong, wide range of weights and widths, for large headlines), `fraunces` (serif, calm and elegant), `manrope` (clear, for text). Any other OFL font of Google Fonts may be used: `image_assets.py font` fetches it once without asking; say which font you downloaded (`downloaded: true`). Never link a font server. `image_assets.py font` puts one beside the pages and returns the `@font-face` rule to copy into the style. The directions differ in their fonts.
- **Spacing with rhythm.** One spacing scale, generous space between sections (about 5rem or more on desktop), related things close together.
- **Few colours.** Background, text and one accent for actions, from the confirmed palette. Dark and light areas may alternate to separate sections.
- **Changing layout.** Neighbouring sections are built differently (split image and text, numbered list, wide band, cards). Not three equal cards after another, no default gradients, no decorative icon rows, no heavy shadows.
- **Real content.** Text drafts from the brief and the knowledge. No invented facts, no sections about things that do not exist (no team section without a team).
- **Phones count too.** Everything works at 375 px without sideways scrolling; tap targets are large enough.

## Look before the person does
Open every page with the host's browser tool, once at desktop width (about 1440 px) and once at phone width (375 px), scroll through it and look at a screenshot of each part. Check: hierarchy visible at first glance, spacing even, text readable on its background and on images, nothing cut off or overlapping, no face or subject cropped by the layout at either width, no sideways scrolling, the action easy to find. Then judge the whole: would this page stand next to a good agency's work, or does it look like an early template? If the latter, change layout, type or picture, not only details. Fix what fails and look again before registering or showing it.
If there is no browser that can be used, say that the drafts were not looked at; never claim a check that did not happen.
