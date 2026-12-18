/**
 * Idlewood Capital — click-to-zoom photo lightbox
 */
(function () {
  "use strict";

  function createLightbox() {
    var el = document.createElement("div");
    el.className = "lightbox";
    el.setAttribute("role", "dialog");
    el.setAttribute("aria-modal", "true");
    el.setAttribute("aria-label", "Image gallery");
    el.innerHTML =
      '<button type="button" class="lightbox-close" aria-label="Close">&times;</button>' +
      '<button type="button" class="lightbox-nav lightbox-prev" aria-label="Previous">&#10094;</button>' +
      '<img src="" alt="">' +
      '<button type="button" class="lightbox-nav lightbox-next" aria-label="Next">&#10095;</button>';
    document.body.appendChild(el);
    return el;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var triggers = Array.prototype.slice.call(
      document.querySelectorAll("[data-lightbox]")
    );
    if (!triggers.length) return;

    var groups = {};
    triggers.forEach(function (t) {
      var g = t.getAttribute("data-lightbox") || "default";
      if (!groups[g]) groups[g] = [];
      groups[g].push(t);
    });

    var box = createLightbox();
    var img = box.querySelector("img");
    var currentGroup = [];
    var index = 0;

    function show(i) {
      index = (i + currentGroup.length) % currentGroup.length;
      var t = currentGroup[index];
      img.src = t.getAttribute("data-full") || t.getAttribute("src") || t.href;
      img.alt = t.getAttribute("alt") || "";
      box.classList.add("is-open");
      document.body.style.overflow = "hidden";
    }

    function close() {
      box.classList.remove("is-open");
      document.body.style.overflow = "";
      img.src = "";
    }

    triggers.forEach(function (t) {
      t.style.cursor = "zoom-in";
      t.addEventListener("click", function (e) {
        e.preventDefault();
        var g = t.getAttribute("data-lightbox") || "default";
        currentGroup = groups[g];
        show(currentGroup.indexOf(t));
      });
    });

    box.querySelector(".lightbox-close").addEventListener("click", close);
    box.querySelector(".lightbox-prev").addEventListener("click", function () {
      show(index - 1);
    });
    box.querySelector(".lightbox-next").addEventListener("click", function () {
      show(index + 1);
    });
    box.addEventListener("click", function (e) {
      if (e.target === box) close();
    });
    document.addEventListener("keydown", function (e) {
      if (!box.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(index - 1);
      if (e.key === "ArrowRight") show(index + 1);
    });
  });
})();
