/* git-serious double-tap demo strip: the refresh timer.
 *
 * Same shape as the table panel (panel-table.js _startAutoRefresh): re-fetch the panel's
 * fragment through the enclosing page slot's hx-get on a timer, with a refresh-now button.
 * The strip is the only card panel today; when the mechanism graduates into tap_web this
 * file goes with it (req-git-serious-double-tap-page-strip).
 *
 * The panel template holds no inline script: TAP 0.10 serves pages with a content security
 * policy that runs only scripts from /static/ or carrying the page's nonce, and a panel that
 * arrives by htmx cannot carry that nonce. So this file starts from the markup, once per
 * strip, on page load and when htmx adds or replaces a strip. The period is read from the
 * root's data-dts-refresh attribute; a strip without it has no timer.
 */
(function () {
  "use strict";

  var STRIP = "section.dts[data-dts-refresh]";

  function wire(root) {
    // The mark is an attribute, so a browser check can see that this file ran.
    if (root.hasAttribute("data-dts-refresh-wired")) return;
    var slot = root.closest("[hx-get]");
    var ui = root.querySelector("[data-dts-refresh-ui]");
    var seconds = parseInt(root.getAttribute("data-dts-refresh") || "", 10);
    var htmx = window.htmx;
    if (!slot || !ui || !(seconds > 0) || !htmx) return;
    root.setAttribute("data-dts-refresh-wired", "");
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "dts-refresh-btn"; btn.textContent = "\u21bb";
    btn.setAttribute("aria-label", "Refresh now");
    var left = document.createElement("span"); left.className = "dts-refresh-left";
    ui.appendChild(btn); ui.appendChild(left);
    var remaining = seconds;
    var refresh = function () {
      btn.disabled = true; btn.textContent = "\u27f3";
      htmx.ajax("GET", slot.getAttribute("hx-get"), { target: slot, swap: "innerHTML" });
    };
    var timer = setInterval(function () {
      if (!document.contains(root)) { clearInterval(timer); return; }   // fragment replaced
      remaining -= 1; left.textContent = remaining > 0 ? remaining + "s" : "";
      if (remaining <= 0) { remaining = seconds; refresh(); }
    }, 1000);
    left.textContent = seconds + "s";
    btn.addEventListener("click", refresh);
  }

  function start(root) {
    var scope = root && root.querySelectorAll ? root : document;
    if (scope.matches && scope.matches(STRIP)) wire(scope);
    Array.prototype.slice.call(scope.querySelectorAll(STRIP)).forEach(wire);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { start(document); });
  } else {
    start(document);
  }
  // A strip arrives, and is replaced on each refresh, by htmx after the page loaded.
  document.addEventListener("htmx:afterSettle", function (evt) { start(evt.target || document); });
})();
