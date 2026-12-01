# design: pictures

## Where they come from, in this order
1. **The person's own photos.** Ask once whether there are any, and take them with `image_assets.py add`; the source file stays as it is.
2. **Pictures already in the library** (`image_assets.py list`, each with its description). Reuse them across directions, revisions and later layout proposals whenever subject and shape fit; generating costs quota. Say which pictures you reuse and how many new ones are needed, and generate a new one only when none fits or the person wants a new one.
3. **Generated pictures.** In Claude: `image_assets.py generate`, which uses Codex on this computer; let the command run (it can take several minutes). In Codex: create the picture with your own image generation and take the file with `add --origin ai`.
4. Without any picture, design with type and colour areas. Never draw people, silhouettes or icons in place of a photo.

## Ask before generating
Generating uses the person's quota and sends the description to OpenAI. Say how many pictures you want to create and what each shows, then wait for an explicit yes; one yes covers exactly those pictures, and their words are the `--statement`. A later new picture needs a new yes. Never put names, addresses or other personal data into a description.

## Describe the picture for the layout
Say subject, setting, light, colour accents from the palette and the shape. Say where the calm free area is that the headline needs, and keep the subject away from the edges that get cropped on a phone. Ask for a believable photo without text or logos. A generated person is never presented as the person or their team: no portrait "of you", no team picture.

## Put it beside the draft
`image_assets.py use --image <file> --into directions` (or the revision number) copies it to `assets/` of that folder; the page loads it as `assets/<file>` and nothing else. A page with a generated picture (`ki-...`) shows a small visible label in an element with `data-demo-image` (for example "KI-Demobild"). Every picture has a fitting `alt` text.
