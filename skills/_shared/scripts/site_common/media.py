"""Images of a website's drafts (R47), shared by every skill that needs a picture. Standard library only.

    .drafts/<site-id>/images/<origin>-<label>-<hash12>.<ext>   the library, with a <file>.json note beside each image
    <draft folder>/assets/<the same file name>                 the copy a draft page shows

The origin is `ki` (generated) or `foto` (the person's own). The fonts shipped with the plugin are put beside a draft page
the same way, as `font-<family>-<hash12>.ttf` with their licence. The name carries the start of the content hash, so a file can
never change under its name; a registered revision stays what it was without further records.
"""
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from messages_base import Failure

from . import flowstate
from .project_layout import DRAFTS

MAX_IMAGE = 20 * 1024 * 1024
ORIGINS = {"ai": "ki", "own": "foto"}
LABEL_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FILE_RE = re.compile(r"^(ki|foto)-[a-z0-9]+(-[a-z0-9]+)*-([0-9a-f]{12})\.(png|jpg|webp)$|^font-[a-z]+-([0-9a-f]{12})\.ttf$")
FONTS = {"archivo": ("Archivo", "100 900", "62% 125%"), "fraunces": ("Fraunces", "100 900", None), "manrope": ("Manrope", "200 800", None)}
GENERATE_SECONDS = 600
INSTRUCTION = ("Use your built-in image generation tool (no API key, no scripts that call an API) to create exactly one image. "
               "No text, no logos and no watermarks in the picture. Save it as image.png in the current working directory. "
               "If you have no built-in image generation tool, say so and do nothing else. The picture: ")


def library(root: Path, site: str) -> Path:
    flowstate.project_dir(root, site)      # refuses an invalid site ID
    return Path(root) / DRAFTS / site / "images"


def _kind(raw: bytes):
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "png"
    if raw.startswith(b"\xff\xd8\xff"):
        return "jpg"
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp"
    return None


def read_image(root: Path, path: Path):
    """The bytes of an image inside the project, None when absent."""
    flowstate._no_links(root, path)
    if not path.exists():
        return None
    if not path.is_file() or path.stat().st_size > MAX_IMAGE:
        raise Failure('IMAGE_INVALID', path=str(path), detail=f"{path} is not a regular file of at most {MAX_IMAGE} bytes")
    return path.read_bytes()


def matches_name(name: str, raw: bytes) -> bool:
    found = FILE_RE.match(name)
    return bool(found) and raw is not None and hashlib.sha256(raw).hexdigest().startswith(found.group(3) or found.group(5))


def licence_name(font_file: str) -> str:
    return font_file.rsplit("-", 1)[0] + "-OFL.txt"


def _words(label: str, alt: str):
    if not LABEL_RE.match(label or ""):
        raise Failure('IMAGE_NAME', value=label, detail="a name uses lowercase letters, digits and single hyphens")
    if not (alt or "").strip():
        raise Failure('IMAGE_ALT', detail="every image needs a short description of what it shows (--alt)")


def _store(root, site, raw, label, alt, origin, description, source) -> dict:
    kind = _kind(raw or b"")
    if not kind:
        raise Failure('IMAGE_INVALID', path=str(source), detail="only PNG, JPEG and WebP images are used")
    name = f"{ORIGINS[origin]}-{label}-{hashlib.sha256(raw).hexdigest()[:12]}.{kind}"
    path = library(root, site) / name
    kept = read_image(root, path)
    if kept is None:
        with flowstate._tracked() as done:
            flowstate._ignore_drafts(root)
            flowstate.write_atomic(root, path, raw)
            done.append(path)
            note = {"origin": origin, "alt": alt.strip(), "description": description}
            flowstate.write_atomic(root, path.with_name(name + ".json"), flowstate.dumps(note))
            done.append(path.with_name(name + ".json"))
    return {"state": "stored" if kept is None else "unchanged", "image": name, "origin": origin,
            "path": str(path.relative_to(root))}


def add(root: Path, site: str, source: str, label: str, alt: str, origin: str) -> dict:
    """Take an existing picture into the library; the source file stays as it is."""
    _words(label, alt)
    path = Path(source)
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_IMAGE:
        raise Failure('IMAGE_INVALID', path=str(path), detail="the source is not a regular image file of an allowed size")
    return _store(root, site, path.read_bytes(), label, alt, origin, None, path)


def generate(root: Path, site: str, label: str, alt: str, description: str, statement: str) -> dict:
    """One new picture through Codex's built-in image generation. It uses the person's quota and sends the description to
    OpenAI, so it needs their explicit yes."""
    if not (statement or "").strip():
        raise Failure('STATEMENT_NEEDED', detail="generating uses the person's quota: their explicit yes is needed (--statement)")
    _words(label, alt)
    if not (description or "").strip():
        raise Failure('IMAGE_DESCRIPTION', detail="the picture to generate needs a description (--description)")
    codex = shutil.which("codex")
    if not codex:
        raise Failure('IMAGE_TOOL_MISSING', detail="the command codex is not installed or not on the PATH")
    with tempfile.TemporaryDirectory() as work:
        command = [codex, "exec", "--skip-git-repo-check", "--sandbox", "workspace-write", "-C", work,
                   INSTRUCTION + description.strip()]
        try:
            done = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=GENERATE_SECONDS)
        except subprocess.TimeoutExpired as error:
            raise Failure('IMAGE_NOT_CREATED', detail="codex did not finish in time") from error
        made = Path(work) / "image.png"
        usable = made.is_file() and not made.is_symlink() and made.stat().st_size <= MAX_IMAGE
        raw = made.read_bytes() if usable else b""
        if done.returncode != 0 or not _kind(raw):
            raise Failure('IMAGE_NOT_CREATED', detail=(done.stdout + done.stderr).strip()[-600:] or "no image was written")
        return _store(root, site, raw, label, alt, "ai", description.strip(), made)


def use(root: Path, site: str, image: str, into: str) -> dict:
    """Copy a library image beside the draft pages of `directions` or of an unregistered revision."""
    raw = read_image(root, library(root, site) / image) if FILE_RE.match(image or "") else None
    if not matches_name(image or "", raw) or image.startswith("font-"):
        raise Failure('IMAGE_UNKNOWN', value=image, detail="no such image in the library of this website")
    path = _draft_assets(root, site, into) / image
    if read_image(root, path) is None:
        flowstate.write_atomic(root, path, raw)
    return {"state": "copied", "reference": f"assets/{image}"}


def font(context, root: Path, site: str, family: str, into: str) -> dict:
    """Put one shipped font and its licence beside the draft pages and return the style rule that loads it."""
    if family not in FONTS:
        raise Failure('FONT_UNKNOWN', value=family, detail="shipped fonts: " + ", ".join(sorted(FONTS)))
    source = context.fonts / f"{family}.ttf"
    licence = context.fonts / f"{family}-OFL.txt"
    if not source.is_file() or not licence.is_file():
        raise Failure('PLUGIN_INCOMPLETE', path=str(source))
    raw = source.read_bytes()
    name = f"font-{family}-{hashlib.sha256(raw).hexdigest()[:12]}.ttf"
    folder = _draft_assets(root, site, into)
    for path, content in ((folder / name, raw), (folder / licence_name(name), licence.read_bytes())):
        if read_image(root, path) is None:
            flowstate.write_atomic(root, path, content)
    shown, weights, widths = FONTS[family]
    rule = (f"@font-face{{font-family:'{shown}';src:url('assets/{name}') format('truetype');font-weight:{weights};"
            + (f"font-stretch:{widths};" if widths else "") + "font-display:swap}")
    return {"state": "copied", "reference": f"assets/{name}", "family": shown, "style_rule": rule}


def _draft_assets(root: Path, site: str, into: str) -> Path:
    """The `assets` folder of `directions` or of an unregistered revision."""
    if into == "directions":
        folder = flowstate.designs_dir(root, site) / "directions"
    elif into.isdigit() and int(into) > 0:
        record = flowstate._require_writable(root, site)
        if any(r["revision"] == int(into) for r in record["design"]["revisions"]):
            raise Failure('DESIGN_REVISION_CHANGED', value=int(into), detail="a registered revision takes no new image")
        folder = flowstate.revision_dir(root, site, int(into))
    else:
        raise Failure('IMAGE_TARGET', value=into, detail="--into takes 'directions' or a revision number")
    if not folder.is_dir():
        raise Failure('DESIGN_REVISION_MISSING', path=str(folder), detail="the draft folder does not exist yet")
    return folder / "assets"


def listing(root: Path, site: str) -> dict:
    folder = library(root, site)
    images = []
    for path in sorted(folder.glob("*")) if folder.is_dir() else []:
        if FILE_RE.match(path.name) and not path.name.startswith("font-"):
            note = path.with_name(path.name + ".json")
            entry = {"image": path.name}
            if note.is_file() and not note.is_symlink():
                entry.update(json.loads(note.read_text(encoding="utf-8")))
            images.append(entry)
    return {"state": "ok", "images": images}
