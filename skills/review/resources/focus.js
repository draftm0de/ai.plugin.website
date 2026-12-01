// Run after one real Tab key press: what has the focus now and can it be seen? Returns a JSON string; changes nothing visible.
// It keeps its own text in the tab's session storage, so that every later run is the short call eval(sessionStorage.getItem('wm-focus')).
(function wmFocus() {
  try { sessionStorage.setItem('wm-focus', '(' + wmFocus + ')()'); } catch { /* no storage: the whole script is passed again */ }
  const element = document.activeElement;
  if (!element || element === document.body || element === document.documentElement) return JSON.stringify({ selector: null });
  const part = (node) => {
    if (node.id) return '#' + node.id;
    const classes = [...node.classList].filter((name) => !/^astro-/.test(name)).slice(0, 2);
    return node.tagName.toLowerCase() + classes.map((name) => '.' + name).join('');
  };
  const parent = element.parentElement;
  const own = part(element);
  const selector = own.startsWith('#') || !parent || parent === document.body ? own : part(parent) + ' > ' + own;
  const look = () => {
    const style = getComputedStyle(element);
    const box = element.getBoundingClientRect();
    return {
      outline: style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) > 0 ? style.outline : 'none',
      rest: [style.boxShadow, style.borderColor, style.borderWidth, style.backgroundColor, style.color, style.textDecoration,
        box.width, box.height, box.top >= -1 && box.left >= -1 && box.bottom <= innerHeight + 1 && box.right <= innerWidth + 1].join('|'),
    };
  };
  const focused = look();
  const onscreen = element.getBoundingClientRect().bottom > 0 && element.getBoundingClientRect().top < innerHeight &&
    element.getBoundingClientRect().right > 0 && element.getBoundingClientRect().left < innerWidth;
  element.blur();
  const plain = look();
  element.focus({ preventScroll: true });
  return JSON.stringify({ selector, visible: onscreen && (focused.outline !== plain.outline || focused.rest !== plain.rest) });
})()
