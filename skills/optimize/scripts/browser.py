"""Judge what the browser showed (R38). `resources/collect.js` and `focus.js` only read; every rule is here.

Input:  {"pages": [{"url": "/", "view": <collect.js>, "zoomed": <collect.js at 640 px width or less>,
                    "tab": {"complete": true, "steps": [<focus.js after each Tab>]}}]}
A check of a page counts as done only when its data is there: `view` gives contrast, `zoomed` gives zoom, `tab` with
`complete` (the walk left the page or came round) gives keyboard. The screen reader check (the names it announces, from
`view`) is judged only when the person asked for it; otherwise nothing of it is added or ended.
"""
import re

from messages_base import Failure

CHECKS = ("contrast", "keyboard", "zoom")      # part of every audit
ON_REQUEST = ("screenreader",)                   # only when the person asks
ZOOM_WIDTH = 640          # 200 % of a 1280 px window
RGB_RE = re.compile(r"^rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$")
SRGB_RE = re.compile(r"^color\(srgb\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)(?:\s*/\s*([\d.]+%?))?\s*\)$")
WHITE = (255.0, 255.0, 255.0)


def parse_color(text):
    """((r, g, b), alpha) or None for a notation this check cannot measure."""
    for pattern, scale in ((RGB_RE, 1), (SRGB_RE, 255)):
        hit = pattern.match(text or "")
        if hit:
            alpha = hit.group(4) or "1"
            alpha = float(alpha[:-1]) / 100 if alpha.endswith("%") else float(alpha)
            return tuple(float(hit.group(i)) * scale for i in (1, 2, 3)), alpha
    return None


def _over(top, alpha, below):
    return tuple(t * alpha + b * (1 - alpha) for t, b in zip(top, below))


def _luminance(rgb):
    channel = [c / 255 for c in rgb]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channel]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(color, backgrounds):
    """WCAG ratio of the text colour on its stacked backgrounds (nearest first, white below); None if not measurable."""
    below = WHITE
    for text in reversed(backgrounds):
        layer = parse_color(text)
        if layer is None:
            return None
        below = _over(*layer, below)
    front = parse_color(color)
    if front is None:
        return None
    high, low = sorted((_luminance(_over(*front, below)), _luminance(below)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def required_ratio(size, weight):
    return 3.0 if size >= 24 or (size >= 18.66 and weight >= 700) else 4.5


def _raw(url, check, name, detail, message, cls="warning"):
    return {"family": "browser", "class": cls, "criterion": f"browser.{check}.{name}", "location": url,
            "detail": detail[:160], "message": message, "occurrences": 1}


def _contrast(url, view, unmeasured):
    worst = {}
    for item in view["texts"]:
        ratio = None if item["image"] else contrast_ratio(item["color"], item["backgrounds"])
        if ratio is None:
            unmeasured.append(f"{url} {item['selector']}")
            continue
        needed = required_ratio(item["size"], item["weight"])
        if ratio < needed and (item["selector"] not in worst or ratio < worst[item["selector"]][0]):
            worst[item["selector"]] = (ratio, needed, item.get("sample", ""))
    return [_raw(url, "contrast", "low", selector, f"contrast {ratio:.2f}:1, at least {needed}:1 needed, for \"{sample}\"")
            for selector, (ratio, needed, sample) in worst.items()]


def _screenreader(url, view):
    return ([_raw(url, "screenreader", "name-missing", s, "control without a name for assistive technology") for s in view["unnamed"]]
            + [_raw(url, "screenreader", "hidden-focusable", s, "reachable by keyboard but hidden from screen readers") for s in view["hiddenFocusable"]])


def _zoom(url, zoomed):
    found = []
    if zoomed["scrollWidth"] > zoomed["width"] + 1:
        found.append(_raw(url, "zoom", "sideways-scroll", "",
                          f"at 200 % the page scrolls sideways ({zoomed['scrollWidth']} px in {zoomed['width']} px); outside: "
                          + (", ".join(zoomed["overflowing"]) or "not determined")))
    found += [_raw(url, "zoom", "text-clipped", s, "at 200 % text is cut off") for s in zoomed["clipped"]]
    return found


def _keyboard(url, view, tab):
    steps = [s for s in tab["steps"] if s.get("selector")]
    reached = {s["selector"] for s in steps}
    found = [_raw(url, "keyboard", "focus-invisible", s, "the keyboard focus cannot be seen")
             for s in sorted({s["selector"] for s in steps if not s["visible"]})]
    found += [_raw(url, "keyboard", "unreachable", s, "not reached with the Tab key") for s in view["focusable"] if s not in reached]
    found += [_raw(url, "keyboard", "order-forced", s, "a positive tabindex forces the Tab order") for s in view["positiveTabindex"]]
    return found


def evaluate(document, path, screenreader=False) -> dict:
    """{"raw": findings, "covered": {(check, url)}, "unmeasured": [...]}; a coded failure for data of another shape."""
    raw, covered, unmeasured = [], set(), []
    try:
        for page in document["pages"]:
            url, view, zoomed, tab = page["url"], page.get("view"), page.get("zoomed"), page.get("tab")
            if not isinstance(url, str) or not url.startswith("/"):
                raise ValueError("url")
            if view:
                raw += _contrast(url, view, unmeasured)
                covered.add(("contrast", url))
            if view and screenreader:
                raw += _screenreader(url, view)
                covered.add(("screenreader", url))
            if zoomed and zoomed["width"] <= ZOOM_WIDTH:
                raw += _zoom(url, zoomed)
                covered.add(("zoom", url))
            if view and tab and tab.get("complete") is True and (tab["steps"] or not view["focusable"]):
                raw += _keyboard(url, view, tab)
                covered.add(("keyboard", url))
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        raise Failure('INPUT_UNREADABLE', path=str(path), more=f"not browser results: {error!r}") from error
    merged = {}
    for item in raw:
        merged.setdefault((item["criterion"], item["location"], item["detail"]), item)
    return {"raw": list(merged.values()), "covered": covered, "unmeasured": sorted(set(unmeasured))}
