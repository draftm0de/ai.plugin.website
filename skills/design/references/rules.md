# design: rules and self-review

## Rules every draft follows
The goal is a page that looks made for this website, not a generic template.
- **One strong entry.** The first screen says what is offered and what to do, with a large headline and one clear action. Where the website lives from people, rooms or products, the first screen carries a large photo (`images.md`), preferably across the whole width with the headline on a darkened or calm area. No drawn figures, silhouettes or icon placeholders.
- **Clear type hierarchy.** Headlines much larger than the body text (for example `clamp(2.5rem, 6vw, 5rem)`), tight line height for headlines, 1.5 to 1.7 for text, at most about 70 characters per line. Two type families at most: the shipped fonts, fetched OFL fonts or system fonts. Shipped: `archivo` (strong, wide range of weights and widths, for large headlines), `fraunces` (serif, calm and elegant), `manrope` (clear, for text). Any other OFL font of Google Fonts may be used: `image_assets.py font` fetches it once without asking; say which font you downloaded (`downloaded: true`). Never link a font server. `image_assets.py font` puts one beside the pages and returns the `@font-face` rule to copy into the style. The directions differ in their fonts.
- **Cards and tiles.** Content starts at the top with the same inner padding in every card; headings of cards in one row stand on one line. Never push text to the bottom or the middle of a card to fill its height.
- **Spacing with rhythm.** One spacing scale, generous space between sections (about 5rem or more on desktop), related things close together.
- **Few colours.** Background, text and one accent for actions, from the confirmed palette. Dark and light areas may alternate to separate sections.
- **Changing layout.** Neighbouring sections are built differently (split image and text, numbered list, wide band, cards). Not three equal cards after another, no default gradients, no decorative icon rows, no heavy shadows.
- **Plenty of text.** Pages read like a finished website: write full sample text from the brief and the knowledge, also invented descriptions, how a visit or order goes, common questions, what to bring. A visible note in an element with `data-sample-text` (for example "Beispieltext") says that the texts are samples. What someone could check stays a marked open item (`data-open-fact`): prices, address, phone, qualifications, counts, results and promises of healing. No invented reviews or quotes of customers or patients, no sections about things that do not exist (no team section without a team).
- **Header that stays.** A header with navigation stays at the top while the page scrolls (`position: sticky; top: 0`). After the first 10px it turns into a compact form (less height, smaller logo, solid background, fine line; transparent over a hero picture at the start) and blends softly, also on the way back, without scripts: `@supports (animation-timeline: scroll()) { header { animation: compact linear both; animation-timeline: scroll(); animation-range: 10px 90px } }`. Outside that rule the header already looks compact and solid, which is what other browsers show. The main action stays in the header. On phones it is one narrow row with a menu that opens (`details`, no scripts). Jump targets get `scroll-margin-top` so they do not hide under it.
- **Submenu.** When a menu entry leads to a group of subpages of the page plan (for example "Rechtsgebiete" with family, inheritance and tenancy law), the navigation of every page and template gets a submenu for it. The entry itself stays a link to its overview page, which also lists the subpages, so nothing depends on the submenu. There are no scripts, so the submenu is pure CSS: desktop opens it on hover and on keyboard focus (`:hover` and `:focus-within`), it closes when the pointer and the focus leave, its links are tab-reachable and nothing shifts in the layout; it never hides under the sticky header or beyond the screen edge. Closing with Escape or by click is not promised. Phone: inside the open phone menu (`details`) the entry shows its subpages as an indented list without any hover, tap targets stay large. The current subpage is marked (`aria-current`).
- **Phones count too.** Everything works at 375 px without sideways scrolling; tap targets are large enough.

## Patterns
Choose by content and audience, not by habit; these are the building blocks.

| Pattern | Fits when | Example |
| --- | --- | --- |
| Tiles, equal or of different sizes (bento) | several offers of the same weight | focus areas of a practice, product features |
| Numbered steps | something has an order | from the first request to the end of a treatment |
| Image and text in alternation | something is worth showing | treatments, rooms, work samples |
| Wide statement band | one message should stay | "one contact person" |
| Questions that open (`details`, no scripts) | visitors are unsure | prescription, first visit |
| Info cards | quick facts are looked for | hours, place, contact |
| Table or comparison | values are compared | mostly technical and software pages |

A worked-out page uses at least four different patterns after the first screen and never the same one twice in a row. The three directions use different patterns. When the person names a pattern ("focus areas as tiles"), use it.

## Look before the person does
Open every page with the host's browser tool, once at desktop width (about 1440 px) and once at phone width (375 px), scroll through it and look at a screenshot of each part. Check: hierarchy visible at first glance, spacing even, text readable on its background and on images, nothing cut off or overlapping, no face or subject cropped by the layout at either width, no sideways scrolling, the action easy to find. At both widths also measure: pass the whole of `../resources/layout-check.js` to the browser's JavaScript tool. Every finding is fixed and measured again before the person sees the page; if a finding is intended, say so to the person instead of hiding it. Without a JavaScript tool say that the page was not measured.
Then judge the whole: would this page stand next to a good agency's work, or does it look like an early template? If the latter, change layout, type or picture, not only details. Fix what fails and look again before registering or showing it.
If there is no browser that can be used, say that the drafts were not looked at; never claim a check that did not happen.
