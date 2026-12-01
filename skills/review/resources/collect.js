// Read-only snapshot of the shown page for `audit.py browser`. Changes nothing and decides nothing: scripts/browser.py judges.
// Run as one expression in the host's browser; it returns a JSON string.
// It keeps its own text in the tab's session storage, so that every later run is the short call eval(sessionStorage.getItem('wm-collect')).
(function wmCollect() {
  try { sessionStorage.setItem('wm-collect', '(' + wmCollect + ')()'); } catch { /* no storage: the whole script is passed again */ }
  const signature = (element) => {
    const part = (node) => {
      if (node.id) return '#' + node.id;
      const classes = [...node.classList].filter((name) => !/^astro-/.test(name)).slice(0, 2);
      return node.tagName.toLowerCase() + classes.map((name) => '.' + name).join('');
    };
    const parent = element.parentElement;
    const own = part(element);
    return own.startsWith('#') || !parent || parent === document.body ? own : part(parent) + ' > ' + own;
  };
  const shown = (element) => {
    const style = getComputedStyle(element);
    const box = element.getBoundingClientRect();
    return style.visibility !== 'hidden' && style.display !== 'none' && Number(style.opacity) > 0 && box.width > 1 && box.height > 1;
  };
  const backgrounds = (element) => {
    const colors = [];
    for (let node = element; node; node = node.parentElement) {
      const style = getComputedStyle(node);
      if (style.backgroundImage !== 'none') return { colors, image: true };
      const color = style.backgroundColor;
      if (color !== 'rgba(0, 0, 0, 0)' && color !== 'transparent') {
        colors.push(color);
        if (!/(rgba\(.*,\s*0?\.\d+\)|\/\s*0?\.\d+%?\))$/.test(color)) break;
      }
    }
    return { colors, image: false };
  };
  const texts = new Map();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const text = node.textContent.trim();
    const element = node.parentElement;
    if (!text || !element || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(element.tagName) || !shown(element)) continue;
    const style = getComputedStyle(element);
    const behind = backgrounds(element);
    const entry = { selector: signature(element), color: style.color, backgrounds: behind.colors, image: behind.image,
      size: parseFloat(style.fontSize), weight: Number(style.fontWeight) };
    const key = JSON.stringify(entry);
    if (!texts.has(key)) texts.set(key, { ...entry, sample: text.slice(0, 40) });
  }
  const named = (element) => {
    const referenced = (element.getAttribute('aria-labelledby') || '').split(/\s+/)
      .map((id) => id && document.getElementById(id)?.textContent || '').join('');
    return [element.getAttribute('aria-label'), referenced, element.innerText, element.getAttribute('title'),
      element.getAttribute('alt'), ...[...(element.labels || [])].map((label) => label.textContent),
      ...[...element.querySelectorAll('img[alt], svg title, [aria-label]')].map((child) =>
        child.getAttribute('alt') || child.getAttribute('aria-label') || child.textContent),
      ['submit', 'button', 'reset'].includes(element.type) && element.tagName === 'INPUT' ? element.value || element.type : '']
      .some((value) => value && value.trim());
  };
  const controls = [...document.querySelectorAll('a[href], button, input, select, textarea, summary, [tabindex]')]
    .filter((element) => !element.disabled && element.type !== 'hidden' && shown(element));
  const clipped = [...document.body.querySelectorAll('*')].filter((element) => {
    const style = getComputedStyle(element);
    return shown(element) && element.clientWidth > 1 && element.innerText?.trim() &&
      ['hidden', 'clip'].includes(style.overflowX) && element.scrollWidth > element.clientWidth + 1;
  });
  const root = document.documentElement;
  const beyond = [...document.body.querySelectorAll('*')]
    .filter((element) => shown(element) && element.getBoundingClientRect().right > root.clientWidth + 1);
  return JSON.stringify({
    path: location.pathname,
    scheme: matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light',
    width: root.clientWidth,
    scrollWidth: root.scrollWidth,
    texts: [...texts.values()],
    unnamed: [...new Set(controls.filter((element) => element.matches('a[href], button, input, select, textarea, summary') && !named(element)).map(signature))],
    hiddenFocusable: [...new Set(controls.filter((element) => element.tabIndex >= 0 && element.closest('[aria-hidden="true"]')).map(signature))],
    positiveTabindex: [...new Set(controls.filter((element) => element.tabIndex > 0).map(signature))],
    focusable: [...new Set(controls.filter((element) => element.tabIndex >= 0 && !(element.type === 'radio' && !element.checked)).map(signature))],
    overflowing: [...new Set(beyond.map(signature))].slice(0, 5),
    clipped: [...new Set(clipped.map(signature))],
  });
})()
