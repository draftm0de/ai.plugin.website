#!/usr/bin/env python3
"""Website plugin, skill `preview`: pick the site, write its dev-server entry into `.claude/launch.json`, print a JSON result.

`.claude/launch.json` is a Claude-desktop-specific artifact (see references/preview.md); it is not a Codex integration.
`--language` sets the language of messages and questions.
Exit codes: 0 resolved, 1 stopped (the finished message on stderr), 2 a question (`ask` and `options` in the JSON).
The caller starts the server with the returned launch name and opens the url. The skill's own start path is `control.py`.
"""
import json
import os
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "_shared" / "scripts"))   # shared package `site_common` (resolver, manifest validator, errors)

from messages_base import Failure, plugin_name_from  # noqa: E402
from site_common import manifest, sites  # noqa: E402
from site_common.errors import Ask  # noqa: E402
from website_messages import changed, run_command  # noqa: E402

SKILL_DIR = HERE.parent
RES = SKILL_DIR / "templates"   # templates of this skill, inside the plugin (never a developer path, never written to)
LAUNCH_NAME = "website-manager-{name}"


def configure(p):
    p.add_argument("site", nargs="?", help="domain, folder, title or alias")
    p.add_argument("--page", default="/", help="path to open, e.g. /about.html")
    p.add_argument("--cwd", help="working directory of the conversation")
    p.add_argument("--last", help="site used last in this conversation")
    p.add_argument("--root", help="repository root (default: current directory)")


def render(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text


def launch_entry(component: dict) -> dict:
    """The dev-server entry of a component, rendered from the type's template."""
    template = RES / "launch" / f"{component['type']}.json.tpl"
    if not template.is_file():
        raise Failure('PLUGIN_INCOMPLETE', path=str(template))
    name = LAUNCH_NAME.format(name=component["name"])
    return json.loads(render(template.read_text(encoding="utf-8"),
                             {"launch_name": name, "path": component["path"], "port": component["port"]}))


def _checked_launch_file(root: Path) -> Path:
    """`.claude/launch.json` of the project, after a metadata-only check (lstat, no content access): `.claude` must be absent or a real
    directory (not a symlink, not a broken one either), `launch.json` absent or a regular file (not a symlink, not a broken one,
    not a directory or special file). Nothing behind a link is ever read, overwritten or removed."""
    directory = root / ".claude"
    file = directory / "launch.json"
    for path, what, ok in ((directory, "directory", stat.S_ISDIR), (file, "regular file", stat.S_ISREG)):
        try:
            mode = os.lstat(path).st_mode
        except FileNotFoundError:
            continue
        except OSError as error:
            raise Failure('LAUNCH_UNINSPECTABLE', path=str(path), more=str(error)) from error
        if stat.S_ISLNK(mode):
            raise Failure('LAUNCH_LINK', path=str(path))                       # a broken link counts too
        if not ok(mode):
            raise Failure('LAUNCH_WRONG_KIND', path=str(path), detail=f"not a {what}")
    return file


def write_launch(root: Path, component: dict, written: list = None) -> str:
    """Write the own entry; `written` receives True when the file was actually written."""
    entry = launch_entry(component)
    name = entry["name"]
    file = _checked_launch_file(root)
    if os.path.lexists(file):
        try:
            fd = os.open(file, os.O_RDONLY | os.O_NOFOLLOW)
            with os.fdopen(fd, "r", encoding="utf-8") as handle:
                data = json.loads(handle.read())
            configs = data["configurations"]
            if not isinstance(configs, list):
                raise TypeError
        except (ValueError, KeyError, TypeError):
            raise Failure('LAUNCH_DAMAGED', path=str(file)) from None
        except OSError as error:
            raise Failure('LAUNCH_UNUSABLE', path=str(file), more=str(error)) from error
    else:
        data, configs = {"version": "0.0.1", "configurations": []}, []
    if entry in configs:      # identical own entry present: write nothing (contract D2)
        return name
    data["configurations"] = [c for c in configs if c.get("name") != name] + [entry]
    file.parent.mkdir(parents=True, exist_ok=True)
    _checked_launch_file(root)                      # again right before the write (the directory may just have been created)
    try:
        fd = os.open(file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o666)
    except OSError as error:
        raise Failure('LAUNCH_UNUSABLE', path=str(file), more=str(error)) from error
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(data, indent=2) + "\n")
    if written is not None:
        written.append(True)
    return name


def run(args) -> dict:
    root = Path(args.root).resolve() if args.root else Path.cwd().resolve()
    components = sites.load(root)
    result = sites.resolve(components, root, args.site, args.cwd, args.last)
    component = result["component"]
    site_dir = root / component["path"]
    if not site_dir.is_dir():
        raise Failure('SITE_FOLDER_MISSING', path=str(site_dir))
    notes = manifest.require_consistent(root, component)   # contradictions stop here, before anything is written or started
    page = args.page if args.page.startswith("/") else "/" + args.page
    return {
        "site": component["name"], "title": component["title"], "reason": result["reason"],
        "confirm": result["confirm"], "launch_name": write_launch(root, component),
        "port": component["port"], "url": f"http://localhost:{component['port']}{page}",
        "needs_install": not (site_dir / "node_modules").is_dir(), "path": component["path"],
    }


def main(argv=None, out=None, err=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)

    def body(args, language, stream):
        try:
            result = run(args)
        except (Failure, Ask):
            raise
        except Exception as error:          # the launch entry is written: whether anything changed is not known
            raise Failure('FILE_OPERATION_FAILED', changed=changed("unsure", language), more=str(error)) from error
        stream.write(sites.as_json(result) + "\n")

    return run_command("preview", argv, plugin_name_from(__file__), configure, body, out or sys.stdout, err or sys.stderr, Ask)


if __name__ == "__main__":
    sys.exit(main())
