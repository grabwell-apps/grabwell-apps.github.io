#!/usr/bin/env python3
"""Builds the Grabwell Utilities site from products.json: index.html and one <slug>/index.html per product.

Run `python3 build.py` after changing products.json, then commit the generated files (GitHub Pages serves them as
they are). Download buttons find the newest release on GitHub when the page opens, so a new release needs no rebuild.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://grabwell-apps.github.io"
ORG = "https://github.com/grabwell-apps"
REQUESTS = ORG + "/app-requests/discussions/categories/ideas?discussions_q=category%3AIdeas+sort%3Atop"
DOWNLOAD_ICON = ('<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
                 'stroke-linejoin="round" aria-hidden="true"><path d="M10 3v10M5.5 8.5 10 13l4.5-4.5M4 17h12"/></svg>')
products = json.loads((ROOT / "products.json").read_text())


def page(title, description, body, depth, url, image="assets/logo.png"):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/png" href="{up}assets/favicon.png">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
  <a class="brand" href="{up or './'}"><img src="{up}assets/logo.png" alt="">Grabwell Utilities</a>
  <nav class="nav"><a href="{up or './'}#apps">Apps</a><a href="{REQUESTS}">Request an app</a><a class="wide" href="{ORG}">GitHub</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site-footer"><div class="wrap">
  <span>Grabwell Utilities: free, open-source Mac apps. No accounts, no ads, no tracking.</span>
  <span><a href="{ORG}">GitHub</a> · <a href="{REQUESTS}">Request an app</a></span>
</div></footer>
</body>
</html>
"""


def home():
    cards = "\n".join(f"""  <a class="card" href="{p['slug']}/">
    <img src="assets/icons/{p['slug']}.png" alt="" width="64" height="64">
    <h2>{escape(p['name'])}</h2>
    <p>{escape(p['tagline'])}</p>
    <span class="more">Learn more and download →</span>
  </a>""" for p in products)
    body = f"""<section class="hero">
  <img class="logo" src="assets/logo.png" alt="Grabwell Utilities logo" width="88" height="88">
  <h1>Free Mac apps that do<br>one job well.</h1>
  <p>Screenshots, downloads, PDFs, code, clipboard, sound, typing, Urdu publishing and more: small, fast apps for your Mac. Free and open
  source, with no account, no ads and nothing sent anywhere you didn't choose.</p>
  <div class="pills"><span class="pill">Free</span><span class="pill">Open source (MIT)</span><span class="pill">macOS 14 or later</span><span class="pill">Private by default</span></div>
</section>
<section id="apps" class="grid" aria-label="Apps">
{cards}
</section>
<section class="cta">
  <h2>Which app should we make next?</h2>
  <p>Tell us the app you're missing on your Mac, or vote for other people's ideas. The most wanted ones go first.</p>
  <a class="button" href="{REQUESTS}">Request or vote for an app</a>
</section>"""
    return page("Grabwell Utilities: free Mac apps", "Free, open-source Mac apps that do one job well: "
                + ", ".join(p["name"] for p in products) + ".", body, 0, "")


def product(p):
    repo = f"{ORG}/{p['repo']}"
    sections = "\n".join(f"""  <div class="feature">
    <h3>{escape(s['title'])}</h3>
    <ul>{''.join(f'<li>{escape(i)}</li>' for i in s['items'])}</ul>
  </div>""" for s in p["sections"])
    shot = ""
    if p.get("shot"):
        shot = f"""<figure class="shot"><img src="../assets/shots/{p['shot']}" alt="{escape(p['shotAlt'])}" loading="lazy">
  <figcaption>{escape(p['shotAlt'])}</figcaption></figure>"""
    extra = f'<p class="note">{escape(p["extraNote"])}</p>' if p.get("extraNote") else ""
    app_name = escape(p["name"])
    body = f"""<a class="back" href="../">← All apps</a>
<section class="product-hero" data-repo="{p['repo']}" data-requires="{escape(p['requires'])}">
  <img src="../assets/icons/{p['slug']}.png" alt="{app_name} icon" width="120" height="120">
  <div>
    <h1>{app_name}</h1>
    <p class="tagline">{escape(p['tagline'])}</p>
    <p class="summary">{escape(p['summary'])}</p>
    <div class="actions">
      <a class="button" id="download" href="{repo}/releases/latest">{DOWNLOAD_ICON}<span>Download from GitHub</span></a>
      <a class="button secondary" href="{repo}">Source code</a>
    </div>
    <p class="release-meta" id="release-meta">Free · {escape(p['requires'])}</p>
  </div>
</section>
{shot}
<h2 class="section">Features</h2>
<div class="features">
{sections}
</div>
<h2 class="section">Install</h2>
<ol class="steps">
  <li>Download the <code>.dmg</code> above, open it, and drag <strong>{app_name}</strong> into Applications.</li>
  <li>Open it. The app is free and isn't signed with a paid Apple Developer ID, so the first time macOS won't open
  it: go to <strong>System Settings › Privacy &amp; Security</strong> and click <strong>Open Anyway</strong>.</li>
  <li>That's it. <code>INSTALL.txt</code> in each release has the same steps, and the
  <a href="{repo}#readme">guide on GitHub</a> explains every feature.</li>
</ol>
{extra}
<section id="files-section" hidden>
  <h2 class="section">Files in the latest release</h2>
  <ul class="files" id="files"></ul>
  <p class="note"><code>SHA256SUMS.txt</code> lets you check the files: <code>shasum -a 256 -c SHA256SUMS.txt</code>.
  Older versions are on the <a href="{repo}/releases">releases page</a>.</p>
</section>
<script src="../assets/app.js" defer></script>"""
    return page(f"{p['name']}: free for Mac", p["tagline"] + " Free and open source.", body, 1, f"{p['slug']}/",
                image=f"assets/icons/{p['slug']}.png")


(ROOT / "index.html").write_text(home())
# Apps with "ownSite": true have their own site in <slug>/ (made by build_<slug>.py); only their home card is made here.
made = [p for p in products if not p.get("ownSite")]
for p in made:
    (ROOT / p["slug"]).mkdir(exist_ok=True)
    (ROOT / p["slug"] / "index.html").write_text(product(p))
print(f"built index.html and {len(made)} product pages ({len(products) - len(made)} apps have their own site)")
