#!/usr/bin/env python3
"""Builds the PowerToys for Mac site in powertoys-for-mac/: a landing page, one page per tool, an install guide,
a sitemap and a share picture. build.py leaves this folder alone ("ownSite": true in products.json).

Screenshots live in powertoys-for-mac/img/. To take new ones from the app's repository, run
`python3 build_powertoys_for_mac.py --shots <powertoys-for-mac repo>/docs/images`.
Everything here describes the released version: only add a tool or feature once it is in a published release."""
import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "powertoys-for-mac"
SITE = "https://grabwell-apps.github.io/powertoys-for-mac/"
REPO = "https://github.com/grabwell-apps/powertoys-for-mac"
ORG_SITE = "https://grabwell-apps.github.io/"
REQUIRES = "macOS 14 or later · Apple silicon"
DISCLAIMER = ("PowerToys for Mac is an independent project by Grabwell Utilities and is not affiliated with Microsoft; "
              "PowerToys is a trademark of Microsoft Corporation, used here only to say what kind of tools this app offers.")
e = html.escape

# Simple line icons (24×24, stroke = currentColor).
ICONS = {
    "zones": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16M15 4v16"/>',
    "workspaces": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 13 9 5 9-5"/><path d="m3 17.5 9 4.5 9-4.5" opacity=".6"/>',
    "filetools": '<path d="m4 20 11-11"/><path d="m13 7 4 4"/><path d="M18 3v3M16.5 4.5h3M20 9v2M19 10h2M9 3v2M8 4h2"/>',
    "previews": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/>',
    "disk": '<circle cx="12" cy="12" r="9"/><path d="M12 3v9l6.4 6.4"/>',
    "system": '<path d="M2 12h4l3-7 4 14 3-7h6"/>',
    "network": '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l4 9M17 7l-4 9M7.2 6h9.6"/>',
    "awake": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9Z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/>',
    "pointer": '<path d="m5 3 14 7-6 2-2 6-6-15Z"/><path d="M19 17l2 2M3 21l2-2M20 3l-2 2" opacity=".6"/>',
    "presenter": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M17 5.5a4 4 0 0 1 0 5M19.5 3a7.5 7.5 0 0 1 0 10"/>',
    "download": '<path d="M12 4v11"/><path d="m7 11 5 5 5-5"/><path d="M5 20h14"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9L12 3Z"/>',
    "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.4 8.3 8 9 4.6-.7 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
}


def icon(name, size=24, cls="ico"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


# ---- The tools (v0.1.1) -------------------------------------------------------------------------------------------
TOOLS = [
    dict(slug="window-zones", key="zones", name="Window Zones", group="Windows",
         title="Window Zones: snap windows into zones on your Mac",
         summary="Lay out zones on each display and drop windows into them. Snap to halves and corners, move windows "
                 "from anywhere inside them, and pin a live copy of a window on top.",
         parts=[("Drag to zones", "Hold ⇧ while you drag a window and drop it into a zone of your layout."),
                ("Layouts you draw yourself", "Start from columns, rows, a grid or a priority grid, or draw your own. Each display keeps its own layout."),
                ("Zone shortcuts", "⌃⌥⌘ shortcuts open the layout editor, switch between layouts 0–9 and move through the windows in a zone."),
                ("Snap at screen edges", "Drag a window to an edge or corner for a half, a quarter or an action of your own. Off until you switch it on."),
                ("Palette on the green button", "Hover over a window's green button for a palette of places. Off until you switch it on."),
                ("Grab and move", "Hold ⌃⌘ and drag anywhere in a window to move it; right-drag to resize. Off until you switch it on."),
                ("Pin a copy on top", "⌃⌥⌘T floats a live copy of the front window above the others.")],
         shot=("zone-layouts.png", "The Zone Layouts window with column, row, grid and priority grid templates"),
         keys=[("⌃⌥⌘`", "Open or close the layout editor"), ("⌃⌥⌘] / ⌃⌥⌘[", "Next or previous window in the same zone"),
               ("⌃⌥⌘T", "Pin a copy of the front window on top"), ("⇧ + drag", "Drop a window into a zone")],
         perms="Accessibility (to move and resize other apps' windows) and Screen Recording (for pinned live copies)."),
    dict(slug="workspaces", key="workspaces", name="Workspaces", group="Windows",
         title="Workspaces: open a set of apps in their places on your Mac",
         summary="Save the apps you work with and where their windows go, then open the whole set in one step. Windows "
                 "go back where they belong when you plug in a display, wake the Mac or open an app.",
         parts=[("Workspaces", "Named sets of apps, each opened in its place on the right display, in one step."),
                ("Put windows back", "After a display change, sleep or an app launch, windows return to their stored places."),
                ("Profiles for display setups", "Different window places for the laptop alone, the desk with a monitor, or a projector."),
                ("From scripts too", "Launch or apply a workspace from the command line or a grabwell-toolbox:// link.")],
         keys=[("⌃⌥⌘W", "Open or close the Workspaces editor")],
         perms="Accessibility, to move other apps' windows into place."),
    dict(slug="file-tools", key="filetools", name="File Tools", group="Files",
         title="Batch rename, resize and convert files on your Mac",
         summary="Rename hundreds of files with a live preview and Undo. Resize, crop, convert and recolour pictures, "
                 "edit their tags, create new files from your templates and check checksums, right from Finder's menu.",
         parts=[("Batch rename", "Rename many files and folders at once with a live preview, rules, regular expressions, counters and dates. Undo puts them back."),
                ("Resize and convert pictures", "Presets for sizes and formats (HEIC, WebP and AVIF where your Mac writes them), metadata and rotation."),
                ("New file from templates", "New File Here in Finder's right-click menu, made from your own templates folder."),
                ("Checksums", "MD5, SHA-1, SHA-256 and more, checked against checksum files or a pasted hash."),
                ("Drop zones and watched folders", "Convert files dropped on coloured tiles, or as they arrive in a folder. Off until you switch it on.")],
         shot=("batch-rename.png", "Batch Rename showing twelve photos and their new names before anything changes"),
         perms="None. Finder's right-click menu needs the app's Finder extension switched on in System Settings."),
    dict(slug="previews", key="previews", name="Previews", group="Files",
         title="Quick Look previews for code, Markdown, CSV and JSON on your Mac",
         summary="Press Space in Finder to see code in colour, Markdown as a page with tables, maths and diagrams, CSV "
                 "tables, JSON trees, SVG, 3D models and G-code. Nothing in a file runs and nothing loads from the web.",
         parts=[("Code in colour", "121 languages, with light and dark themes of your choice."),
                ("Markdown as a page", "Headings, tables, maths and Mermaid diagrams."),
                ("Data files", "CSV as a table and JSON as a tree."),
                ("Pictures and models", "SVG drawings, 3D models and G-code toolpaths."),
                ("Safe by design", "Nothing in a file runs and nothing is loaded from the web while you look at it."),
                ("A sample window", "Try themes and see why a file shows the way it does before you press Space.")],
         shot=("preview-markdown.png", "A Markdown trip plan shown as a page with a table and a formula"),
         perms="None. Switch on the app's Quick Look extensions in System Settings › General › Login Items & Extensions."),
    dict(slug="file-search", key="search", name="File Search", group="Files",
         title="Instant file search for your Mac",
         summary="Find any file by name as you type, from an index that stays current. Search inside documents and PDFs, "
                 "filter by size, date or picture size, bookmark searches, and rename, move or open results in place.",
         parts=[("Results as you type", "Names match the moment you type, from an index that keeps itself up to date."),
                ("Filters", "Audio, documents, pictures, video, folders, archives and apps, plus size, date and picture size."),
                ("Inside documents", "Search the text inside documents and PDFs when you need more than names."),
                ("Bookmarks", "Keep the searches you run often one click away."),
                ("Act in place", "Rename, move, open or reveal results without leaving the list."),
                ("File lists", "Save a list of files and open it again later, or export results.")],
         shot=("file-search.png", "File Search listing matching photos while the search is typed"),
         perms="Full Disk Access to see every folder (names and sizes only). You can pick folders instead."),
    dict(slug="disk-space", key="disk", name="Disk Space", group="Disk",
         title="See what fills your Mac's disk, free",
         summary="See what takes up space as a tree next to a treemap, sunburst or bubble map. Find duplicates and similar "
                 "photos, clean caches and junk with the reason for each item, and uninstall apps with every file they left.",
         parts=[("Space map", "A tree next to a treemap, sunburst or bubbles, with reports, filters and export."),
                ("Duplicates", "Identical files, similar names, music and similar photos, with safe selection."),
                ("Cleaner", "Caches, logs and other junk, each with its reason, reviewed before it goes to the Trash; large and old files."),
                ("Uninstaller", "Removes an app together with the files it leaves behind."),
                ("Trash watcher", "Offers an app's leftovers when you drag the app to the Trash in Finder. Off until you switch it on.")],
         shot=("disk-space.png", "Disk Space showing a folder as a sorted list next to a treemap"),
         perms="Full Disk Access to read names and sizes in protected folders. You can pick folders instead."),
    dict(slug="system-diagnostics", key="system", name="System Diagnostics", group="System",
         title="Process viewer and system information for your Mac",
         summary="A process viewer with an inspector, what's holding a file or a disk that won't eject, network "
                 "connections, login items and launch agents, drive health, system information, USB devices and a menu bar monitor.",
         parts=[("Processes", "Every process with CPU, memory, energy, disk and network, as a list or a tree, with an inspector."),
                ("What's using this", "Which processes hold a file or folder open, also when a disk won't eject."),
                ("Connections", "Every TCP and UDP endpoint with the process that owns it."),
                ("Launch items", "What starts with your Mac, with an editor for your own agents."),
                ("Drive health", "Each drive's health verdict, details, temperature and alarms."),
                ("System information", "CPU, memory, disk, network, GPU, battery, sensors and the hardware tree."),
                ("USB devices", "Devices connected now and seen before, with plug-in actions."),
                ("Menu bar monitor", "Readings in the menu bar with a popup and alerts. Off until you switch it on.")],
         perms="Full Disk Access, to read names and sizes in protected folders. Without it, protected places are left out."),
    dict(slug="network-tools", key="network", name="Network Tools", group="Network",
         title="Hosts file editor, network scanner and DNS switcher for Mac",
         summary="Edit the hosts file safely with profiles, scan your network for devices and open ports, see traffic per "
                 "app with alerts, and switch DNS servers with a speed test.",
         parts=[("Hosts editor", "Edit the hosts file as a table or as text, with profiles, undo and backups."),
                ("Network scanner", "Find the devices on your network, their names, makers and open ports."),
                ("Traffic per app", "Which apps use the network, with graphs, usage totals and alerts."),
                ("DNS switcher", "Time DNS servers, then switch to the fastest, for IPv4 and IPv6.")],
         perms="Local Network (for the scanner). Saving the hosts file or switching DNS asks for an administrator password."),
    dict(slug="keep-awake", key="awake", name="Keep Awake", group="Everyday",
         title="Keep your Mac awake, free",
         summary="Keep the Mac awake for a while, until a time, while an app or download runs, or by rules such as a "
                 "display, power or a schedule, with its own menu bar icon.",
         parts=[("For a while or until a time", "Pick a duration or a clock time, and extend it while it runs."),
                ("While something runs", "Until an app quits, a process ends or a download finishes."),
                ("Rules", "Stay awake when a display is plugged in, on power, or on a schedule."),
                ("Screen on or off", "Keep the display on too, or only keep the Mac itself awake."),
                ("Its own menu bar icon", "Start and stop it from its own icon in the menu bar.")],
         perms="None. Keeping a MacBook awake with the lid closed asks for an administrator password."),
    dict(slug="pointer-tools", key="pointer", name="Pointer Tools", group="Everyday",
         title="Find the pointer, highlight clicks and crosshairs on Mac",
         summary="Find the pointer with a double ⌃ or a shake, show clicks, add a spotlight or crosshairs, jump between "
                 "displays and wrap the pointer around screen edges.",
         parts=[("Find my pointer", "Press ⌃ twice or shake the mouse to spotlight the pointer."),
                ("Click highlighter and halo", "Circles or ripples where you click, a halo or a spotlight around the pointer."),
                ("Crosshairs", "Lines through the pointer across the whole screen."),
                ("Pointer jump", "A map of your displays: click to move the pointer there."),
                ("Pointer wrap", "Leave one screen edge and the pointer comes back at the opposite edge."),
                ("Gliding cursor", "Click anywhere with one key, using sweeping lines you stop with presses.")],
         keys=[("⌃ ⌃", "Press Control twice to find the pointer")],
         perms="Accessibility and Input Monitoring, to notice the keys and clicks you use as triggers."),
    dict(slug="presenter-tools", key="presenter", name="Presenter Tools", group="Everyday",
         title="Show keystrokes, draw on screen and zoom on your Mac",
         summary="Show the keys you press in on-screen bubbles, draw on the screen, zoom in on part of it, and run a break "
                 "timer during talks and recordings.",
         parts=[("Keystroke display", "The keys you press in bubbles on screen, with clicks if you like. Password fields are never shown."),
                ("Draw on screen", "Hold a key and draw: pen, highlighter, shapes, arrows and text."),
                ("Zoom", "Zoom into a still picture of the screen and draw on it."),
                ("Break timer", "A full-screen countdown you can change while it runs.")],
         perms="Input Monitoring (to show keystrokes) and Screen Recording (for zoom)."),
]
TOOL_BY_KEY = {t["key"]: t for t in TOOLS}

SHOTS = [
    ("settings-home.png", "Settings", "Switch each tool on or off; changes apply at once."),
    ("batch-rename.png", "Batch rename", "Every new name is shown before anything changes."),
    ("disk-space.png", "Disk Space", "A tree next to a treemap, so the biggest folders stand out."),
    ("preview-markdown.png", "Previews", "Markdown as a page, with tables and maths."),
    ("file-search.png", "File Search", "Results while you type, with filters."),
    ("zone-layouts.png", "Window Zones", "Pick a layout or draw your own."),
    ("quick-access.png", "Quick access", "Every tool one click away in the menu bar."),
    ("keyboard.png", "Keyboard", "Every shortcut in one list, with conflicts flagged."),
]

FAQ = [
    ("Is PowerToys for Mac really free?",
     "Yes. No price, no trial, no ads, no account and no in-app purchases. The code is open under the MIT licence."),
    ("Is this the official PowerToys?",
     "No. It's an independent app built from scratch for the Mac, and it is not affiliated with Microsoft. It offers the "
     "same kinds of everyday tools, made to feel at home on macOS."),
    ("Why does macOS warn me the first time I open it?",
     "The app isn't signed with a paid Apple Developer ID. Open it once, then click Open Anyway in System Settings › "
     "Privacy & Security; after that it opens like any other app. The install guide shows each step."),
    ("Will it slow my Mac down?",
     "A tool does nothing until you switch it on or open its window, so you only pay for what you use. Switch off "
     "anything you don't need in Settings."),
    ("Which Macs does it run on?",
     "Macs with Apple silicon (M1 or later) and macOS 14 Sonoma or later. Intel Macs aren't supported yet."),
    ("Does it collect any data?",
     "No. No accounts, no analytics and no error reports are sent. It only goes online for things you switch on or ask "
     "for, such as update checks, which you can turn off."),
    ("Can I script it?",
     "Yes. Install the command line tool from Settings › General, then grabwell-toolbox help lists every tool's actions. "
     "grabwell-toolbox:// links work from scripts and the Shortcuts app."),
    ("Where do I report a bug or ask for a feature?",
     "Open an issue on GitHub, or use Report a bug in the app's menu bar panel, which prepares a report you can look at "
     "before sending."),
]


# ---- Page frame ---------------------------------------------------------------------------------------------------
def frame(path, title, description, body, image="img/og.png", extra_head=""):
    depth = path.count("/")
    up = "../" * depth
    url = SITE + path
    tools_menu = "".join(f'<a href="{up}{t["slug"]}/">{icon(t["key"], 18)}{e(t["name"])}</a>' for t in TOOLS)
    footer_tools = "".join(f'<li><a href="{up}{t["slug"]}/">{e(t["name"])}</a></li>' for t in TOOLS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="PowerToys for Mac">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b5fd9">
<link rel="icon" type="image/png" href="{up}img/icon-64.png">
<link rel="apple-touch-icon" href="{up}img/icon-256.png">
<link rel="stylesheet" href="{up}assets/site.css">
{extra_head}</head>
<body>
<header class="top"><div class="wrap top-in">
  <a class="brand" href="{up or './'}"><img src="{up}img/icon-64.png" alt="" width="28" height="28">PowerToys for Mac</a>
  <nav class="nav" aria-label="Main">
    <details class="menu"><summary>Tools</summary><div class="menu-list">{tools_menu}</div></details>
    <a href="{up}#screenshots">Screenshots</a>
    <a href="{up}install/">Install</a>
    <a href="{up}#faq">FAQ</a>
    <a class="gh" href="{REPO}" aria-label="PowerToys for Mac on GitHub">{icon("github", 18)}<span>GitHub</span></a>
    <a class="btn small" href="{REPO}/releases/latest" data-download>{icon("download", 16)}<span>Download</span></a>
  </nav>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="foot-grid">
    <div class="foot-brand">
      <a class="brand" href="{up or './'}"><img src="{up}img/icon-64.png" alt="" width="28" height="28">PowerToys for Mac</a>
      <p>Everyday tools for your Mac, in one free menu bar app. Free and open source.</p>
    </div>
    <div><h3>Tools</h3><ul>{footer_tools}</ul></div>
    <div><h3>Get it</h3><ul>
      <li><a href="{REPO}/releases/latest">Download</a></li>
      <li><a href="{up}install/">Install guide</a></li>
      <li><a href="{REPO}/blob/main/CHANGELOG.md">What's new</a></li>
      <li><a href="{REPO}/releases">All versions</a></li>
    </ul></div>
    <div><h3>Project</h3><ul>
      <li><a href="{REPO}">Source code</a></li>
      <li><a href="{REPO}/issues">Report a bug</a></li>
      <li><a href="{REPO}/issues/new">Request a feature</a></li>
      <li><a href="{REPO}/blob/main/LICENSE">MIT licence</a></li>
    </ul></div>
    <div><h3>Grabwell Utilities</h3><ul>
      <li><a href="{ORG_SITE}">More free Mac apps</a></li>
      <li><a href="https://github.com/grabwell-apps/app-requests">Ask for an app</a></li>
    </ul></div>
  </div>
  <p class="fine">© 2026 Grabwell Utilities. {e(DISCLAIMER)}</p>
</div></footer>
<script src="{up}assets/site.js" defer></script>
</body>
</html>
"""


def cta_band(up):
    return f"""<section class="band"><div class="wrap band-in">
  <div><h2>Get every tool, free</h2><p>{e(REQUIRES)} · MIT licence · no account</p></div>
  <div class="actions">
    <a class="btn big light" href="{REPO}/releases/latest" data-download>{icon("download", 20)}<span>Download for Mac</span></a>
    <a class="btn big ghost-light" href="{REPO}">{icon("star", 20)}<span>Star on GitHub</span></a>
  </div>
</div></section>"""


def tool_cards(up, skip=None):
    cards = []
    for t in TOOLS:
        if t["key"] == skip:
            continue
        cards.append(f"""<a class="tool" href="{up}{t['slug']}/">
  <span class="tool-ico">{icon(t['key'], 26)}</span>
  <span class="tool-text"><strong>{e(t['name'])}</strong><span>{e(t['summary'].split('. ')[0].rstrip('.'))}.</span></span>
</a>""")
    return '<div class="tools">' + "\n".join(cards) + "</div>"


# ---- Landing page -------------------------------------------------------------------------------------------------
def home():
    up = ""
    shots = "\n".join(f"""<figure class="shot"><a href="img/{f}"><img src="img/{f}" alt="{e(cap)}: {e(text)}" loading="lazy"></a>
  <figcaption><strong>{e(cap)}</strong> {e(text)}</figcaption></figure>""" for f, cap, text in SHOTS)
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]})
    app_ld = json.dumps({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PowerToys for Mac",
                         "operatingSystem": "macOS 14 or later", "applicationCategory": "UtilitiesApplication",
                         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "url": SITE,
                         "downloadUrl": REPO + "/releases/latest", "license": "https://opensource.org/licenses/MIT"})
    head = (f'<script type="application/ld+json">{app_ld}</script>\n'
            f'<script type="application/ld+json">{faq_ld}</script>\n')
    body = f"""<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <p class="kicker">Free · open source · for macOS</p>
    <h1>Everyday power tools for your Mac.</h1>
    <p class="lead">Eleven tools in one menu bar app: snap windows into zones, rename hundreds of files at once,
    preview code and Markdown with a press of Space, find any file as you type, see what fills your disk, and more.
    Switch on only the ones you want.</p>
    <div class="actions">
      <a class="btn big light" href="{REPO}/releases/latest" data-download>{icon("download", 20)}<span>Download for Mac</span></a>
      <a class="btn big ghost-light" href="{REPO}">{icon("star", 20)}<span>Star on GitHub</span></a>
    </div>
    <p class="meta" data-release-meta>Free · {e(REQUIRES)}</p>
  </div>
  <div class="hero-pic"><img src="img/tour.gif" width="960" height="640" alt="A tour of PowerToys for Mac: settings, window zones, batch rename, previews, file search, disk space and the menu bar"></div>
</div></section>

<section class="strip"><div class="wrap strip-in">
  <div><strong>11</strong><span>tools in one app</span></div>
  <div><strong>121</strong><span>code languages in previews</span></div>
  <div><strong>0</strong><span>accounts, ads or tracking</span></div>
  <div><strong>MIT</strong><span>open source licence</span></div>
</div></section>

<section class="sec" id="tools"><div class="wrap">
  <h2>Looking for PowerToys on your Mac?</h2>
  <p class="sec-lead">PowerToys for Mac brings the same kinds of everyday tools to macOS, built from scratch for the
  Mac. Each tool has its own settings page, keyboard shortcuts, menu bar items and command-line actions, and nothing
  runs until you switch it on.</p>
  {tool_cards(up)}
</div></section>

<section class="sec alt" id="screenshots"><div class="wrap">
  <h2>See it in action</h2>
  <p class="sec-lead">Real screenshots of the current version. Click any picture to see it full size.</p>
  <div class="shots">{shots}</div>
</div></section>

<section class="sec"><div class="wrap two">
  <div>
    <h2>Made for the Mac</h2>
    <ul class="ticks">
      <li>One Settings window with search, and a Keyboard page that lists every shortcut and flags conflicts.</li>
      <li>Everything one click away from the menu bar, with light and dark themes.</li>
      <li>Back up and restore every setting in one file.</li>
      <li>A command line (<code>grabwell-toolbox</code>) and <code>grabwell-toolbox://</code> links for scripts and the Shortcuts app.</li>
      <li>Native on Apple silicon, for macOS 14 Sonoma or later.</li>
    </ul>
  </div>
  <div class="privacy">
    {icon("shield", 34, "ico big-ico")}
    <h2>Private by default</h2>
    <p>Everything stays on your Mac: no accounts, no analytics, no error reports sent. Bug reports are a zip file you
    look at and send yourself.</p>
    <p>The app only goes online for things you switch on or ask for, such as update checks (which you can turn off)
    or looking up a file on VirusTotal with your own key.</p>
    <p>Each permission is asked for only when you switch on a tool that needs it, and Settings says which tool uses which.</p>
  </div>
</div></section>

<section class="sec alt" id="install"><div class="wrap">
  <h2>Install in a minute</h2>
  <ol class="steps">
    <li><strong>Download</strong> the <code>.dmg</code>, open it and drag <strong>PowerToys for Mac</strong> to Applications.</li>
    <li><strong>Open it once.</strong> The app is free and isn't signed with a paid Apple Developer ID, so macOS asks
    first: go to <strong>System Settings › Privacy &amp; Security</strong> and click <strong>Open Anyway</strong>.</li>
    <li><strong>Pick your tools.</strong> The welcome window walks you through choosing tools, opening at login and the
    permissions they need.</li>
  </ol>
  <p><a class="more" href="install/">Read the full install guide →</a></p>
</div></section>

<section class="sec" id="faq"><div class="wrap narrow">
  <h2>Questions</h2>
  <div class="faq">{faq}</div>
</div></section>

{cta_band(up)}"""
    return frame("", "PowerToys for Mac: free everyday tools for your Mac",
                 "Free PowerToys-style tools for macOS: window zones, batch rename, Quick Look previews, instant file "
                 "search, disk space, system and network tools, keep awake and presenter tools. Open source.",
                 body, extra_head=head)


# ---- One page per tool --------------------------------------------------------------------------------------------
def tool_page(t):
    up = "../"
    parts = "\n".join(f"<li><strong>{e(n)}</strong><span>{e(s)}</span></li>" for n, s in t["parts"])
    shot = ""
    if t.get("shot"):
        f, alt = t["shot"]
        shot = f'<figure class="shot wide"><a href="{up}img/{f}"><img src="{up}img/{f}" alt="{e(alt)}"></a></figure>'
    keys = ""
    if t.get("keys"):
        rows = "".join(f"<tr><td><kbd>{e(k)}</kbd></td><td>{e(d)}</td></tr>" for k, d in t["keys"])
        keys = f"""<div class="box"><h2>Default shortcuts</h2><table class="keys">{rows}</table>
<p class="note">Change any of them on the Keyboard page in Settings.</p></div>"""
    body = f"""<section class="tool-hero"><div class="wrap">
  <p class="crumbs"><a href="{up}">PowerToys for Mac</a> › <a href="{up}#tools">{e(t['group'])}</a></p>
  <div class="tool-head">
    <span class="tool-ico large">{icon(t['key'], 40)}</span>
    <div>
      <h1>{e(t['name'])}</h1>
      <p class="lead">{e(t['summary'])}</p>
      <div class="actions">
        <a class="btn" href="{REPO}/releases/latest" data-download>{icon("download", 18)}<span>Download for Mac</span></a>
        <span class="meta" data-release-meta>Free · part of PowerToys for Mac · {e(REQUIRES)}</span>
      </div>
    </div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  {shot}
  <div class="tool-body">
    <div><h2>What it does</h2><ul class="parts">{parts}</ul></div>
    <aside>
      {keys}
      <div class="box"><h2>Permissions</h2><p>{e(t['perms'])}</p>
      <p class="note">The app asks only when you switch the tool on, and you can switch it off again at any time.</p></div>
    </aside>
  </div>
</div></section>
<section class="sec alt"><div class="wrap">
  <h2>The other tools in the app</h2>
  {tool_cards(up, skip=t['key'])}
</div></section>
{cta_band(up)}"""
    return frame(t["slug"] + "/", f"{t['title']} | PowerToys for Mac", t["summary"], body)


# ---- Install guide ------------------------------------------------------------------------------------------------
def install_page():
    up = "../"
    body = f"""<section class="tool-hero"><div class="wrap narrow">
  <p class="crumbs"><a href="{up}">PowerToys for Mac</a> › Install</p>
  <h1>Install PowerToys for Mac</h1>
  <p class="lead">Five minutes from download to your first tool. You need a Mac with Apple silicon and macOS 14 Sonoma or later.</p>
  <div class="actions"><a class="btn" href="{REPO}/releases/latest" data-download>{icon("download", 18)}<span>Download for Mac</span></a>
  <span class="meta" data-release-meta>Free · {e(REQUIRES)}</span></div>
</div></section>
<section class="sec"><div class="wrap narrow guide">
  <h2>1. Download and copy the app</h2>
  <p>Download <code>PowerToys-for-Mac-&lt;version&gt;.dmg</code>, open it, and drag <strong>PowerToys for Mac</strong>
  into the Applications folder. Then eject the disk image.</p>

  <h2>2. Open it the first time</h2>
  <p>PowerToys for Mac is free and isn't signed with a paid Apple Developer ID, so the first time you open it macOS says
  it can't check the app. That's expected. To open it:</p>
  <ol>
    <li>Double-click <strong>PowerToys for Mac</strong> in Applications and close the message.</li>
    <li>Open <strong>System Settings › Privacy &amp; Security</strong>, scroll down, and click <strong>Open Anyway</strong>
    next to PowerToys for Mac. Confirm with your password or Touch ID.</li>
  </ol>
  <p>You only do this once. If you prefer Terminal, this does the same:</p>
  <pre><code>xattr -dr com.apple.quarantine "/Applications/PowerToys for Mac.app"</code></pre>
  <p class="note">Each release comes with <code>SHA256SUMS.txt</code>, so you can check the download with
  <code>shasum -a 256 -c SHA256SUMS.txt</code>. The full source code is on
  <a href="{REPO}">GitHub</a>.</p>

  <h2>3. Pick your tools</h2>
  <p>The welcome window asks which tools you want (Basic, Recommended or Everything), whether to open at login, and
  walks you through the permissions those tools need. You can change all of this later in Settings.</p>
  <figure class="shot wide"><a href="{up}img/settings-home.png"><img src="{up}img/settings-home.png" alt="Settings listing every tool with an on/off switch"></a></figure>

  <h2>4. Switch on the Finder and Quick Look extensions</h2>
  <p>For the Finder right-click menu and the Quick Look previews, switch on the PowerToys for Mac extensions in
  <strong>System Settings › General › Login Items &amp; Extensions</strong>. Settings › General in the app shows their state.</p>

  <h2>Permissions, and why</h2>
  <table class="perm">
    <tr><th>Permission</th><th>Used by</th><th>Why</th></tr>
    <tr><td>Accessibility</td><td>Window Zones, Workspaces, Pointer Tools</td><td>To move and resize other apps' windows.</td></tr>
    <tr><td>Input Monitoring</td><td>Pointer Tools, Presenter Tools</td><td>To notice the keys and clicks you use as triggers, and to show keystrokes. Password fields are never shown, and keys are never stored or sent.</td></tr>
    <tr><td>Screen Recording</td><td>Window Zones, Presenter Tools</td><td>For pinned live copies of windows and for zooming in on the screen. Nothing is recorded to disk unless you save a picture.</td></tr>
    <tr><td>Full Disk Access</td><td>File Search, Disk Space, System Diagnostics</td><td>To read names and sizes in protected folders. You can pick folders instead.</td></tr>
    <tr><td>Local Network</td><td>Network Tools</td><td>For the network scanner.</td></tr>
    <tr><td>Location</td><td>Network Tools</td><td>Only so macOS lets the network meter show your Wi-Fi name. Your location is never read.</td></tr>
    <tr><td>Notifications</td><td>Several tools</td><td>For finished jobs and the alerts you set up.</td></tr>
  </table>

  <h2>Updating and uninstalling</h2>
  <p>The app checks GitHub for new versions (you can turn this off in Settings). To uninstall, quit the app and drag it
  to the Bin. <strong>Settings › General › Remove All My Data</strong> first also deletes its settings and saved layouts.</p>
</div></section>
{cta_band(up)}"""
    return frame("install/", "Install PowerToys for Mac: step-by-step guide",
                 "How to download, open and set up PowerToys for Mac, including the one-time Open Anyway step and "
                 "the permissions each tool needs.", body)


# ---- Share picture ------------------------------------------------------------------------------------------------
def og_image(dest):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    a, b = (38, 110, 224), (110, 60, 200)
    for x in range(W):
        t = x / W; d.line([(x, 0), (x, H)], fill=tuple(int(a[k] * (1 - t) + b[k] * t) for k in range(3)))
    big = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 56)
    small = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 30)
    for f in (big, small):
        try: f.set_variation_by_name("Bold" if f is big else "Regular")
        except Exception: pass
    ic = Image.open(OUT / "img" / "icon-256.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
    im.paste(ic, (70, 80), ic)
    d.text((70, 260), "PowerToys for Mac", font=big, fill="white")
    y = 350
    for line in ("Eleven everyday tools in one", "free menu bar app for macOS.", "Open source · no tracking"):
        d.text((72, y), line, font=small, fill=(230, 236, 255)); y += 44
    shot = Image.open(OUT / "img" / "batch-rename.png").convert("RGBA")
    s = 500 / shot.width; shot = shot.resize((500, int(shot.height * s)), Image.LANCZOS)
    im.paste(shot, (W - 500 - 24, (H - shot.height) // 2 + 10), shot)
    im.save(dest, optimize=True)


def main():
    img = OUT / "img"
    img.mkdir(parents=True, exist_ok=True)
    if "--shots" in sys.argv:
        src = Path(sys.argv[sys.argv.index("--shots") + 1])
        for f in [s[0] for s in SHOTS] + ["tour.gif"]:
            shutil.copy2(src / f, img / f)
        from PIL import Image
        icon_im = Image.open(src / "icon.png").convert("RGBA")
        icon_im.resize((256, 256), Image.LANCZOS).save(img / "icon-256.png", optimize=True)
        icon_im.resize((64, 64), Image.LANCZOS).save(img / "icon-64.png", optimize=True)
    og_image(img / "og.png")

    pages = {"": home(), "install/": install_page()}
    for t in TOOLS:
        pages[t["slug"] + "/"] = tool_page(t)
    for path, text in pages.items():
        (OUT / path).mkdir(parents=True, exist_ok=True)
        (OUT / path / "index.html").write_text(text)
    urls = "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in pages)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    print(f"built {len(pages)} pages in {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
