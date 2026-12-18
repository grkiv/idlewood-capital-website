/**
 * Idlewood Capital — Before/After (or Today/Vision) drag slider
 */
(function () {
  "use strict";

  function initSlider(root) {
    var after = root.querySelector(".compare-after");
    var handle = root.querySelector(".compare-handle");
    var afterImg = after && after.querySelector("img");
    if (!after || !handle) return;

    var pos = 50;
    var dragging = false;

    function setPos(pct) {
      pos = Math.max(2, Math.min(98, pct));
      after.style.width = pos + "%";
      handle.style.left = pos + "%";
      if (afterImg) {
        var w = root.offsetWidth;
        afterImg.style.width = w + "px";
      }
      root.setAttribute("aria-valuenow", String(Math.round(pos)));
    }

    function fromEvent(e) {
      var rect = root.getBoundingClientRect();
      var clientX = e.touches ? e.touches[0].clientX : e.clientX;
      return ((clientX - rect.left) / rect.width) * 100;
    }

    function onStart(e) {
      dragging = true;
      root.classList.add("is-dragging");
      if (e.cancelable) e.preventDefault();
      setPos(fromEvent(e));
    }
    function onMove(e) {
      if (!dragging) return;
      if (e.cancelable) e.preventDefault();
      setPos(fromEvent(e));
    }
    function onEnd() {
      dragging = false;
      root.classList.remove("is-dragging");
    }

    root.addEventListener("mousedown", onStart);
    root.addEventListener("touchstart", onStart, { passive: false });
    window.addEventListener("mousemove", onMove);
    window.addEventListener("touchmove", onMove, { passive: false });
    window.addEventListener("mouseup", onEnd);
    window.addEventListener("touchend", onEnd);

    root.setAttribute("tabindex", "0");
    root.setAttribute("role", "slider");
    root.setAttribute("aria-valuemin", "0");
    root.setAttribute("aria-valuemax", "100");
    root.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") {
        e.preventDefault();
        setPos(pos - 3);
      }
      if (e.key === "ArrowRight") {
        e.preventDefault();
        setPos(pos + 3);
      }
      if (e.key === "Home") {
        e.preventDefault();
        setPos(0);
      }
      if (e.key === "End") {
        e.preventDefault();
        setPos(100);
      }
    });

    function fit() {
      setPos(pos);
    }
    window.addEventListener("resize", fit);
    if (afterImg && afterImg.complete) fit();
    else if (afterImg) afterImg.addEventListener("load", fit);
    else fit();
  }

  function initTabs() {
    var showcase = document.querySelector("[data-compare-showcase]");
    if (!showcase) return;
    var tabs = Array.prototype.slice.call(showcase.querySelectorAll("[data-compare-tab]"));
    var panels = Array.prototype.slice.call(showcase.querySelectorAll("[data-compare-panel]"));

    function activate(id) {
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-compare-tab") === id;
        t.classList.toggle("bg-gray-900", on);
        t.classList.toggle("text-white", on);
        t.classList.toggle("bg-white", !on);
        t.classList.toggle("text-gray-700", !on);
        t.setAttribute("aria-selected", on ? "true" : "false");
      });
      panels.forEach(function (p) {
        var on = p.getAttribute("data-compare-panel") === id;
        p.classList.toggle("hidden", !on);
        if (on) {
          var slider = p.querySelector(".compare-slider");
          if (slider) {
            var ev = window.Event ? new Event("resize") : null;
            if (ev) window.dispatchEvent(ev);
          }
        }
      });
    }

    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        activate(t.getAttribute("data-compare-tab"));
      });
    });
    if (tabs[0]) activate(tabs[0].getAttribute("data-compare-tab"));
  }

  document.addEventListener("DOMContentLoaded", function () {
    Array.prototype.slice.call(document.querySelectorAll(".compare-slider")).forEach(initSlider);
    initTabs();
  });
})();
