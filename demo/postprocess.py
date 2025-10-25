#!/usr/bin/env python3
"""Tidy a wget snapshot of BrewHub so it works as a static GitHub Pages site.

- rewrites leftover absolute links (http://localhost..., "/path", JS window.location) to relative files
- adds a small "static demo" notice and disables form submissions with a friendly message
Usage: postprocess.py <site dir> <base url used for the crawl>
"""
import os
import re
import sys
from html import unescape
from urllib.parse import unquote

OUT, BASE = sys.argv[1], sys.argv[2].rstrip("/")

BANNER = """
<div id="bh-demo-note" role="status" style="position:fixed;right:16px;bottom:16px;z-index:99999;display:flex;align-items:center;gap:10px;
 max-width:calc(100vw - 32px);padding:8px 8px 8px 14px;border-radius:999px;background:rgba(24,20,16,.94);color:#f5f1ea;
 border:1px solid rgba(207,161,93,.45);box-shadow:0 8px 28px rgba(0,0,0,.35);font:500 12.5px/1.3 system-ui,-apple-system,Segoe UI,Roboto,sans-serif">
 <span id="bh-demo-text"><strong style="color:#e9c46a">Live demo</strong> &middot; read-only</span>
 <a href="{root}dashboard.html" style="color:#e9c46a;text-decoration:none">Admin</a>
 <a href="{root}shop.html" style="color:#e9c46a;text-decoration:none">Shop</a>
 <button type="button" aria-label="Hide demo notice" onclick="this.parentNode.remove();try{sessionStorage.setItem('bhDemoNote','0')}catch(e){}"
  style="border:0;background:rgba(255,255,255,.1);color:#f5f1ea;width:24px;height:24px;border-radius:50%;cursor:pointer;line-height:24px;padding:0;font-size:14px">&times;</button>
</div>
<script>
try { if (sessionStorage.getItem('bhDemoNote') === '0') { var n = document.getElementById('bh-demo-note'); n && n.remove(); } } catch (e) {}
document.addEventListener('submit', function (e) {
  e.preventDefault();
  var n = document.getElementById('bh-demo-note');
  if (!n) { n = document.createElement('div'); n.id = 'bh-demo-note'; document.body.appendChild(n); }
  n.setAttribute('style', 'position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:99999;max-width:calc(100vw - 32px);' +
    'padding:10px 16px;border-radius:12px;background:#8a3b1e;color:#fff;font:500 13px/1.4 system-ui,sans-serif;box-shadow:0 8px 28px rgba(0,0,0,.35);text-align:center');
  n.textContent = 'This is a read-only demo, so saving changes is turned off.';
}, true);
</script>
"""


def target_for(path, query=""):
    """Map an app URL path to the file wget would have written, or None."""
    p = path.split("#")[0].lstrip("/")
    if p in ("", "index.php"):
        p = "index"
    if query:
        p += "@" + query
    for cand in (p, p + ".html", p.rstrip("/") + "/index.html"):
        full = os.path.join(OUT, cand)
        if os.path.isfile(full):
            return cand
    return None


def rel(from_file, target):
    return os.path.relpath(os.path.join(OUT, target), os.path.dirname(from_file)).replace(os.sep, "/")


SKIP = re.compile(r"^(#|https?:|mailto:|tel:|javascript:|data:|//)")


def fix_url(url, html_file, root):
    if url.startswith(BASE):
        url = url[len(BASE):] or "/"
    if SKIP.match(url) or not url:
        return None
    if not url.startswith("/"):
        # relative link: keep it if the file exists, otherwise it is a dead
        # template link (e.g. the admin theme's sample pages) - make it a no-op
        path = unescape(url).split("#")[0].split("?")[0]
        target = os.path.normpath(os.path.join(os.path.dirname(html_file), unquote(path)))
        return None if os.path.exists(target) else "#"
    path, _, query = url.partition("?")
    t = target_for(path, query)
    return rel(html_file, t) if t else root + "index.html"


ATTR = re.compile(r'''(href|action)=(["'])([^"']*)\2''')
JSLOC = re.compile(r'''(window\.location(?:\.href)?\s*=\s*)(["'])([^"']+)\2''')

count = 0
for dirpath, _, files in os.walk(OUT):
    for name in files:
        if not name.endswith(".html"):
            continue
        f = os.path.join(dirpath, name)
        depth = os.path.relpath(dirpath, OUT).count(os.sep) + (0 if os.path.relpath(dirpath, OUT) == "." else 1)
        root = "../" * depth
        with open(f, encoding="utf-8", errors="replace") as fh:
            html = fh.read()

        def attr_sub(m):
            new = fix_url(m.group(3), f, root)
            return m.group(0) if new is None else f"{m.group(1)}={m.group(2)}{new}{m.group(2)}"

        def js_sub(m):
            new = fix_url(m.group(3), f, root)
            return m.group(0) if new is None else f"{m.group(1)}{m.group(2)}{new}{m.group(2)}"

        html = ATTR.sub(attr_sub, html)
        html = JSLOC.sub(js_sub, html)
        html = html.replace(BASE, root.rstrip("/") or ".")
        if "bh-demo-note" not in html:
            html = html.replace("</body>", BANNER.replace("{root}", root) + "</body>", 1)
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(html)
        count += 1
print(f"post-processed {count} pages")
