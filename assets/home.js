// Renders the homepage from SITE and ENTRIES, which are defined in registry.js.
// Entries are shown as one list of rows, with the newest entry first.
(function () {
  var site = window.SITE;
  var entries = (window.ENTRIES || []).slice().reverse();

  document.title = site.title;
  document.getElementById("title").textContent = site.title;
  document.getElementById("tagline").textContent = site.tagline;
  document.getElementById("source").href = site.source;

  var list = document.getElementById("list");
  if (entries.length === 0) {
    var empty = document.createElement("p");
    empty.className = "empty";
    empty.textContent = "No " + site.nounPlural + " yet.";
    list.appendChild(empty);
    return;
  }

  entries.forEach(function (entry) {
    var a = document.createElement("a");
    a.className = "entry";
    a.href = entry.path;
    var h2 = document.createElement("h2");
    h2.textContent = entry.name;
    var p = document.createElement("p");
    p.textContent = entry.description;
    var cat = document.createElement("span");
    cat.className = "category";
    cat.textContent = entry.category || "";
    a.appendChild(h2);
    a.appendChild(p);
    a.appendChild(cat);
    list.appendChild(a);
  });
})();
