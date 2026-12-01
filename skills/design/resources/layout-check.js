// R45: measure a draft page in the host's browser. Pass this whole file to the browser's JavaScript tool; the value of the
// last expression is the result: {width, findings: [{kind, where, detail}]}. Read-only: nothing on the page is changed.
(function (win) {
  const doc = win.document;
  const TOLERANCE = 6;      // px that the eye does not notice
  const list = (selector, root) => Array.from((root || doc).querySelectorAll(selector));
  const rect = (el) => el.getBoundingClientRect();
  const style = (el) => win.getComputedStyle(el);
  const shown = (el) => rect(el).width > 0 && rect(el).height > 0 && style(el).visibility !== "hidden";
  const name = (el) => ((el.textContent || "").replace(/\s+/g, " ").trim() || el.tagName).slice(0, 40);
  const findings = [];
  const add = (kind, el, detail) => findings.push({ kind: kind, where: name(el), detail: detail });
  const painted = (el) => {      // a box a visitor sees as a card or tile
    const s = style(el);
    return (s.backgroundColor !== "rgba(0, 0, 0, 0)" && s.backgroundColor !== "transparent") || parseFloat(s.borderTopWidth) > 0;
  };

  // cards that stand side by side: their headings on one line, their inner spacing equal
  list("body *").forEach((parent) => {
    const cards = Array.from(parent.children).filter((c) => shown(c) && painted(c) && c.querySelector("h2, h3, h4"));
    const rows = new Map();
    cards.forEach((c) => {
      const top = Math.round(rect(c).top);
      rows.set(top, (rows.get(top) || []).concat(c));
    });
    rows.forEach((row) => {
      if (row.length < 2) return;
      const offsets = row.map((c) => rect(c.querySelector("h2, h3, h4")).top - rect(c).top);
      if (Math.max(...offsets) - Math.min(...offsets) > TOLERANCE) {
        add("headings-not-aligned", row[0], "headings of cards in one row start " + offsets.map(Math.round).join(", ") +
          " px below their top edge: align the content to the top with equal padding");
      }
      ["paddingTop", "paddingLeft"].forEach((side) => {
        const values = row.map((c) => parseFloat(style(c)[side]));
        if (Math.max(...values) - Math.min(...values) > TOLERANCE) add("padding-differs", row[0], side + " of cards in one row: " + values.join(", "));
      });
    });
  });

  const width = doc.documentElement.clientWidth;
  if (doc.documentElement.scrollWidth > width + 1) {
    add("sideways-scroll", doc.documentElement, "the page is " + doc.documentElement.scrollWidth + " px wide in a " + width + " px window");
  }
  list("h1, h2, h3, h4, p, li, a, button, summary").filter(shown).forEach((el) => {
    const r = rect(el);
    if (r.right > width + 1 || r.left < -1) add("text-outside", el, "reaches outside the window");
    else if (style(el).overflowX === "hidden" && el.scrollWidth > el.clientWidth + 1) add("text-cut", el, "its text is cut off");
  });
  if (width <= 500) {
    list("a, button, summary").filter((el) => shown(el) && style(el).display !== "inline").forEach((el) => {
      if (rect(el).height < 44) add("small-target", el, "only " + Math.round(rect(el).height) + " px high; at least 44");
    });
  }
  return { width: width, findings: findings.slice(0, 40) };
})(window)
