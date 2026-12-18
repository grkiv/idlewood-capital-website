/**
 * Idlewood Capital — shared site behaviors
 * Mobile nav, sticky header, scroll reveal, footer year, forms, accordion
 */
(function () {
  "use strict";

  function qs(sel, root) {
    return (root || document).querySelector(sel);
  }
  function qsa(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  /* Mobile menu */
  function initNav() {
    var btn = qs("#mobile-menu-button");
    var menu = qs("#mobile-menu");
    if (btn && menu) {
      btn.addEventListener("click", function () {
        var open = menu.classList.toggle("hidden") === false;
        btn.setAttribute("aria-expanded", open ? "true" : "false");
      });
      qsa("a", menu).forEach(function (link) {
        link.addEventListener("click", function () {
          menu.classList.add("hidden");
          btn.setAttribute("aria-expanded", "false");
        });
      });
    }

    var nav = qs(".site-nav");
    if (nav) {
      var onScroll = function () {
        if (window.scrollY > 8) nav.classList.add("is-scrolled");
        else nav.classList.remove("is-scrolled");
      };
      onScroll();
      window.addEventListener("scroll", onScroll, { passive: true });
    }
  }

  /* Scroll reveal */
  function initReveal() {
    var nodes = qsa("[data-reveal]");
    if (!nodes.length) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      nodes.forEach(function (n) {
        n.classList.add("is-visible");
      });
      return;
    }
    if (!("IntersectionObserver" in window)) {
      nodes.forEach(function (n) {
        n.classList.add("is-visible");
      });
      return;
    }
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("is-visible");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    nodes.forEach(function (n) {
      io.observe(n);
    });
  }

  /* Footer year */
  function initYear() {
    qsa("[data-year]").forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  /* Accordion */
  function initAccordions() {
    qsa("[data-accordion]").forEach(function (root) {
      qsa(".accordion-trigger", root).forEach(function (btn) {
        btn.addEventListener("click", function () {
          var expanded = btn.getAttribute("aria-expanded") === "true";
          var panelId = btn.getAttribute("aria-controls");
          var panel = panelId ? document.getElementById(panelId) : null;
          btn.setAttribute("aria-expanded", expanded ? "false" : "true");
          if (panel) {
            if (expanded) panel.setAttribute("hidden", "");
            else panel.removeAttribute("hidden");
          }
        });
      });
    });
  }

  /* Contact tabs */
  function initContactTabs() {
    var wrap = qs("[data-contact-tabs]");
    if (!wrap) return;
    var tabs = qsa("[data-tab]", wrap);
    var panels = qsa("[data-tab-panel]", wrap);
    var inquiry = qs("#inquiryType") || qs('[name="inquiryType"]');

    function activate(id) {
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-tab") === id;
        t.classList.toggle("bg-gray-900", on);
        t.classList.toggle("text-white", on);
        t.classList.toggle("bg-white", !on);
        t.classList.toggle("text-gray-700", !on);
        t.setAttribute("aria-selected", on ? "true" : "false");
      });
      panels.forEach(function (p) {
        var on = p.getAttribute("data-tab-panel") === id;
        p.classList.toggle("hidden", !on);
      });
      var map = {
        investor: "Investor Inquiry",
        broker: "Property Acquisition Opportunity",
        leasing: "Tenant / Leasing Inquiry",
        general: "General Inquiry",
      };
      if (inquiry && map[id]) inquiry.value = map[id];
    }

    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        activate(t.getAttribute("data-tab"));
      });
    });

    var hash = (location.hash || "").replace("#", "");
    if (hash && mapHas(hash)) activate(hash);
    else if (tabs[0]) activate(tabs[0].getAttribute("data-tab"));

    function mapHas(id) {
      return tabs.some(function (t) {
        return t.getAttribute("data-tab") === id;
      });
    }
  }

  /* Forms → /api/contact */
  function packExtraFields(form) {
    var extras = [];
    qsa("[data-pack]", form).forEach(function (el) {
      var label = el.getAttribute("data-pack") || el.name;
      var val = (el.value || "").trim();
      if (val) extras.push(label + ": " + val);
    });
    return extras;
  }

  function initForms() {
    qsa("form[data-contact-form]").forEach(function (form) {
      var status = qs("[data-form-status]", form) || qs("#" + form.id + "-status");
      var started = Date.now();

      form.addEventListener("submit", function (e) {
        e.preventDefault();

        var hp = qs('input[name="company_website"]', form);
        if (hp && hp.value) {
          if (status) {
            status.textContent = "Thank you. Your message has been received.";
            status.className = "mt-4 text-sm text-green-700";
          }
          form.reset();
          return;
        }

        if (Date.now() - started < 1200) {
          if (status) {
            status.textContent = "Please wait a moment and try again.";
            status.className = "mt-4 text-sm text-amber-700";
          }
          return;
        }

        var name = (qs('[name="name"]', form) || {}).value || "";
        var email = (qs('[name="email"]', form) || {}).value || "";
        var phone = (qs('[name="phone"]', form) || {}).value || "";
        var inquiryType = (qs('[name="inquiryType"]', form) || {}).value || "General Inquiry";
        var messageEl = qs('[name="message"]', form);
        var message = (messageEl && messageEl.value) || "";

        var extras = packExtraFields(form);
        if (extras.length) {
          message = (message ? message + "\n\n" : "") + extras.join("\n");
        }

        if (!name.trim() || !email.trim() || !message.trim()) {
          if (status) {
            status.textContent = "Please complete name, email, and message.";
            status.className = "mt-4 text-sm text-red-600";
          }
          return;
        }

        var submitBtn = qs('[type="submit"]', form);
        if (submitBtn) {
          submitBtn.disabled = true;
          submitBtn.classList.add("opacity-60");
        }
        if (status) {
          status.textContent = "Sending…";
          status.className = "mt-4 text-sm text-gray-600";
        }

        fetch("/api/contact", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            name: name.trim(),
            email: email.trim(),
            phone: phone.trim(),
            inquiryType: inquiryType,
            message: message.trim(),
          }),
        })
          .then(function (res) {
            if (!res.ok) throw new Error("Request failed");
            return res.json().catch(function () {
              return {};
            });
          })
          .then(function () {
            if (status) {
              status.textContent = "Thank you. Your message has been sent.";
              status.className = "mt-4 text-sm text-green-700";
            }
            form.reset();
            started = Date.now();
          })
          .catch(function () {
            if (status) {
              status.textContent =
                "Something went wrong. Please email info@idlewoodcapital.com directly.";
              status.className = "mt-4 text-sm text-red-600";
            }
          })
          .finally(function () {
            if (submitBtn) {
              submitBtn.disabled = false;
              submitBtn.classList.remove("opacity-60");
            }
          });
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initNav();
    initReveal();
    initYear();
    initAccordions();
    initContactTabs();
    initForms();
  });
})();
