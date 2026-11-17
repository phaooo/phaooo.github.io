// Geophoto site — the only script on these pages. No network requests, no cookies.

// When the app is on the App Store, paste its link here (for example
// "https://apps.apple.com/app/id0000000000"). The "coming soon" mark on every
// page then becomes a download button. Leave it empty until then.
var APP_STORE_URL = "";

(function () {
  // Remember the language a visitor picks, so index.html stops guessing for them.
  var links = document.querySelectorAll("[data-lang]");
  for (var i = 0; i < links.length; i++) {
    links[i].addEventListener("click", function () {
      try {
        localStorage.setItem("geophoto.lang", this.getAttribute("data-lang"));
      } catch (e) {}
    });
  }

  // Going back to the homepage, keep the language of the page the visitor is leaving.
  var home = document.querySelectorAll("[data-home]");
  for (var k = 0; k < home.length; k++) {
    home[k].addEventListener("click", function () {
      try {
        localStorage.setItem("ph-lang", document.documentElement.lang.slice(0, 2));
      } catch (e) {}
    });
  }

  if (!/^https:\/\//.test(APP_STORE_URL)) return;
  var marks = document.querySelectorAll("[data-store]");
  for (var j = 0; j < marks.length; j++) {
    var mark = marks[j];
    var link = document.createElement("a");
    link.className = "cta live";
    link.href = APP_STORE_URL;
    link.rel = "noopener";
    link.innerHTML = mark.innerHTML;
    var label = link.querySelector("[data-label]");
    if (label) label.textContent = mark.getAttribute("data-store");
    mark.parentNode.replaceChild(link, mark);
  }
})();
