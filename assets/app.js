// Fills the download button and file list of a product page from the app's latest GitHub release.
// Without JavaScript (or if GitHub can't be reached) the button still opens the latest release page.
(function () {
  var page = document.querySelector("[data-repo]");
  if (!page) return;
  var repo = page.getAttribute("data-repo");
  var requires = page.getAttribute("data-requires") || "";
  var button = document.getElementById("download");
  var meta = document.getElementById("release-meta");
  var filesSection = document.getElementById("files-section");
  var filesList = document.getElementById("files");
  var api = "https://api.github.com/repos/grabwell-apps/" + repo + "/releases/latest";
  var cacheKey = "release:" + repo;

  function size(bytes) {
    if (bytes >= 1048576) return (bytes / 1048576).toFixed(1) + " MB";
    if (bytes >= 1024) return Math.round(bytes / 1024) + " KB";
    return bytes + " bytes";
  }
  function el(tag, text) { var e = document.createElement(tag); if (text) e.textContent = text; return e; }

  function show(release) {
    var assets = release.assets || [];
    var dmg = assets.filter(function (a) { return /\.dmg$/i.test(a.name); })[0];
    var version = (release.tag_name || "").replace(/^v/, "");
    if (dmg) {
      button.href = dmg.browser_download_url;
      button.querySelector("span").textContent = "Download for Mac";
      meta.textContent = "Version " + version + " · " + size(dmg.size) + (requires ? " · " + requires : "");
    } else {
      meta.textContent = "Version " + version + (requires ? " · " + requires : "");
    }
    if (assets.length && filesList) {
      filesList.textContent = "";
      assets.forEach(function (a) {
        var li = el("li"), link = el("a", a.name);
        link.href = a.browser_download_url;
        li.appendChild(link); li.appendChild(el("span", size(a.size)));
        filesList.appendChild(li);
      });
      filesSection.hidden = false;
    }
  }
  function comingSoon() {
    button.setAttribute("aria-disabled", "true");
    button.href = "https://github.com/grabwell-apps/" + repo;
    button.querySelector("span").textContent = "Coming soon";
    meta.textContent = "No release yet. Watch the repository on GitHub to hear when it's out.";
  }

  var cached = null;
  try { cached = JSON.parse(sessionStorage.getItem(cacheKey) || "null"); } catch (e) { cached = null; }
  if (cached && cached.at > Date.now() - 10 * 60 * 1000) {
    if (cached.release) show(cached.release); else comingSoon();
    return;
  }
  fetch(api, { headers: { Accept: "application/vnd.github+json" } })
    .then(function (r) {
      if (r.status === 404) return null;
      if (!r.ok) throw new Error("GitHub answered " + r.status);
      return r.json();
    })
    .then(function (release) {
      var slim = release ? { tag_name: release.tag_name, assets: (release.assets || []).map(function (a) {
        return { name: a.name, size: a.size, browser_download_url: a.browser_download_url };
      }) } : null;
      try { sessionStorage.setItem(cacheKey, JSON.stringify({ at: Date.now(), release: slim })); } catch (e) {}
      if (slim) show(slim); else comingSoon();
    })
    .catch(function () {
      meta.textContent = "Opens the latest release on GitHub" + (requires ? " · " + requires : "");
    });
})();
