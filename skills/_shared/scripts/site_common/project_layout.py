"""Where the website project keeps its working state per website, shared by setup, the flow and optimize (R36).

    .project/sites/<site-id>/        brief, designs, flow state and the one optimize file of a website

The earlier folder `.project/website/` is not read and never moved: it stops with the way for the person.
"""
import hashlib
import json
import os
from pathlib import Path

from messages_base import Failure

BASE = Path(".project") / "sites"
EARLIER = Path(".project") / "website"
OPTIMIZE = "optimize.json"
FORMAT = "website-manager-optimize-worklist"
VERSION = 2


def require_current_layout(root: Path):
    """Stop while the earlier folder exists, so that its brief and designs are never taken for missing."""
    earlier = Path(root) / EARLIER
    if os.path.lexists(earlier):
        raise Failure('PROJECT_EARLIER_FOLDER', path=str(earlier), new=str(Path(root) / BASE))


def optimize_relative(site: str) -> str:
    return f"{BASE.as_posix()}/{site}/{OPTIMIZE}"


def new_optimize(site: str) -> dict:
    return {"format": FORMAT, "version": VERSION, "site": site, "counters": {}, "last_run": None, "findings": []}


def checksum(state: dict) -> str:
    body = {key: value for key, value in state.items() if key != "checksum"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def render_optimize(state: dict) -> str:
    """The exact text of the optimize file: a hand edit or a cut-off write differs from it."""
    document = dict(state, checksum=checksum(state))
    return json.dumps(document, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
