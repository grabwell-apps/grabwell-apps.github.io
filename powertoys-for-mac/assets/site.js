// Points every Download button at the latest release's .dmg and shows its version and size.
// Without JavaScript, or if GitHub can't be reached, the buttons open the latest release page.
(function () {
  var api = "https://api.github.com/repos/grabwell-apps/powertoys-for-mac/releases/latest";
  var key = "ptm-release";
  var requires = "macOS 14 or later · Apple silicon";

  function size(bytes) { return (bytes / 1048576).toFixed(0) + " MB"; }
  function show(rel) {
    var dmg = (rel.assets || []).filter(function (a) { return /\.dmg$/i.test(a.name); })[0];
    if (!dmg) return;
    var version = (rel.tag_name || "").replace(/^v/, "");
    document.querySelectorAll("[data-download]").forEach(function (a) { a.href = dmg.url; });
    document.querySelectorAll("[data-release-meta]").forEach(function (m) {
      m.textContent = "Free · version " + version + " · " + size(dmg.size) + " · " + requires;
    });
  }

  var cached = null;
  try { cached = JSON.parse(sessionStorage.getItem(key) || "null"); } catch (e) { cached = null; }
  if (cached && cached.at > Date.now() - 10 * 60 * 1000) { show(cached.rel); return; }
  fetch(api, { headers: { Accept: "application/vnd.github+json" } })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (r) {
      var rel = { tag_name: r.tag_name, assets: (r.assets || []).map(function (a) {
        return { name: a.name, size: a.size, url: a.browser_download_url };
      }) };
      try { sessionStorage.setItem(key, JSON.stringify({ at: Date.now(), rel: rel })); } catch (e) {}
      show(rel);
    })
    .catch(function () {});
})();
