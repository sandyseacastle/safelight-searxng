"""Print every CSS rule that matches an element and sets a property: python3 dev/who_sets.py URL SELECTOR PROP [WIDTH]"""
import sys
from playwright.sync_api import sync_playwright

url, sel, prop = sys.argv[1:4]
width = int(sys.argv[4]) if len(sys.argv) > 4 else 1280
JS = """([sel, prop]) => {
  const el = document.querySelector(sel); if (!el) return 'no element';
  const out = [];
  const walk = (rules, media) => { for (const r of rules) {
    if (r.cssRules && !r.selectorText) { const m = r.media ? r.media.mediaText : (r.conditionText || ''); 
      if (!r.media || window.matchMedia(r.media.mediaText).matches) walk(r.cssRules, m); continue; }
    if (!r.selectorText || !r.style) continue;
    let ok = false; try { ok = el.matches(r.selectorText); } catch (e) {}
    if (!ok) continue;
    const v = r.style.getPropertyValue(prop) || r.style.getPropertyValue(prop.replace('inline-start','left'));
    if (v) out.push((media ? '@' + media + ' ' : '') + r.selectorText.slice(0, 160) + ' => ' + v + (r.style.getPropertyPriority(prop) ? ' !important' : ''));
  } };
  for (const s of document.styleSheets) { try { walk(s.cssRules, ''); } catch (e) {} }
  return out.join('\\n');
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
    p = b.new_page(viewport={'width': width, 'height': 860})
    p.goto(url)
    print(p.evaluate(JS, [sel, prop]))
    b.close()
