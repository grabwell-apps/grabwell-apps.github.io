# grabwell-apps.github.io

The Grabwell Utilities website: <https://grabwell-apps.github.io>. A home page lists every app, and each app has its
own page with its features, install steps and a download button.

- **Add or change an app:** edit `products.json` (and put its icon in `assets/icons/<slug>.png`, a screenshot in
  `assets/shots/` if it has one), run `python3 build.py`, and commit the generated pages.
- **New releases need nothing here.** When a page opens, its download button asks GitHub for the app's latest release
  and links straight to the `.dmg`, with the version and size. Without JavaScript it opens the latest release page.
  An app with no release yet shows "Coming soon".

Plain HTML and CSS, no tracking, no third-party scripts. Light and dark mode follow the Mac's setting.
