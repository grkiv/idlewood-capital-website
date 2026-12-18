/**
 * Idlewood Capital — Portfolio Explorer
 * Filters, search, grid/table toggle, Carolinas SVG map sync
 */
(function () {
  "use strict";

  window.IDLEWOOD_PORTFOLIO = [
    {
      slug: "2025-north-davidson",
      name: "2025 North Davidson",
      market: "Charlotte",
      submarket: "NoDa",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "reno",
      statusLabel: "Under Renovation",
      sizeLabel: "8,000 SF",
      image: "assets/images/news/noda-davidson-rendering.webp",
      summary: "Adaptive reuse of a NoDa warehouse into multitenant retail near the LYNX Blue Line.",
      acquired: "2026-08",
      lat: 35.2485,
      lng: -80.8058,
      mx: 38,
      my: 42,
    },
    {
      slug: "south-union-shopping-center",
      name: "South Union Shopping Center",
      market: "Concord",
      submarket: "Concord",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "reno",
      statusLabel: "Under Renovation",
      sizeLabel: "80,184 SF",
      image: "assets/images/portfolio/south-union.jpg",
      summary: "Food Lion-anchored neighborhood center with a planned facade renovation.",
      acquired: "2026-07",
      lat: 35.4089,
      lng: -80.5812,
      mx: 48,
      my: 36,
    },
    {
      slug: "lawyers-square",
      name: "Lawyer's Square",
      market: "Mint Hill",
      submarket: "Mint Hill",
      state: "NC",
      strategy: "Value-Add",
      statusGroup: "active",
      statusLabel: "Active · 100% Occupied",
      sizeLabel: "54,225 SF",
      image: "assets/images/portfolio/lawyers-square.jpg",
      summary: "Anchored neighborhood retail center with 14 tenants in Mint Hill.",
      acquired: "2026-02",
      lat: 35.1796,
      lng: -80.6473,
      mx: 52,
      my: 48,
    },
    {
      slug: "8910-south-tryon",
      name: "8910 South Tryon",
      market: "Charlotte",
      submarket: "Steele Creek",
      state: "NC",
      strategy: "Value-Add",
      statusGroup: "active",
      statusLabel: "Active · Fully Leased",
      sizeLabel: "12,726 SF",
      image: "assets/images/portfolio/8910-south-tryon.jpg",
      summary: "Neighborhood strip retail in Charlotte's Steele Creek area.",
      acquired: "2026-02",
      lat: 35.1392,
      lng: -80.9215,
      mx: 28,
      my: 52,
    },
    {
      slug: "derita-plaza",
      name: "Derita Plaza",
      market: "Charlotte",
      submarket: "Derita",
      state: "NC",
      strategy: "Value-Add",
      statusGroup: "leaseup",
      statusLabel: "Active · Lease-Up",
      sizeLabel: "27,817 SF",
      image: "assets/images/portfolio/derita-plaza.jpg",
      summary: "Neighborhood strip assembled along W Sugar Creek Road near future rail.",
      acquired: "2025-07",
      lat: 35.2794,
      lng: -80.7981,
      mx: 36,
      my: 38,
    },
    {
      slug: "2710-gervais",
      name: "2710 Gervais Street",
      market: "Columbia, SC",
      submarket: "Gervais Street / Forest Hills",
      state: "SC",
      strategy: "Redevelopment",
      statusGroup: "active",
      statusLabel: "Active · 100% Leased",
      sizeLabel: "15,430 SF GLA",
      image: "assets/images/portfolio/2710-gervais.jpg",
      summary: "Neighborhood retail redevelopment on Columbia's Gervais Street corridor.",
      acquired: "2024-01",
      lat: 34.0007,
      lng: -81.0012,
      mx: 62,
      my: 78,
    },
    {
      slug: "noda-tryon-land",
      name: "NoDa Tryon Land",
      market: "Charlotte",
      submarket: "NoDa",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "active",
      statusLabel: "Active",
      sizeLabel: "~1.88 acres",
      image: "assets/images/portfolio/noda-tryon-land.jpg",
      summary: "Covered land assemblage in NoDa near the LYNX Blue Line Extension.",
      acquired: "2022-05",
      lat: 35.2462,
      lng: -80.8104,
      mx: 34,
      my: 40,
    },
    {
      slug: "monroe-road",
      name: "Monroe Road",
      market: "Charlotte",
      submarket: "Oakhurst",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "active",
      statusLabel: "Active · 100% Occupied",
      sizeLabel: "16,086 SF",
      image: "assets/images/portfolio/monroe-road.jpg",
      summary: "Two-phase neighborhood retail redevelopment in Oakhurst.",
      acquired: "2020-09",
      lat: 35.2018,
      lng: -80.7824,
      mx: 42,
      my: 46,
    },
    {
      slug: "city-green",
      name: "City Green",
      market: "Charlotte",
      submarket: "Uptown",
      state: "NC",
      strategy: "Value-Add",
      statusGroup: "active",
      statusLabel: "Active · 100% Leased",
      sizeLabel: "5,184 SF",
      image: "assets/images/portfolio/city-green.jpg",
      summary: "CBD retail condo near Spectrum Center in Uptown Charlotte.",
      acquired: "2016-12",
      lat: 35.2271,
      lng: -80.8431,
      mx: 32,
      my: 44,
    },
    {
      slug: "central-ave",
      name: "Central Avenue",
      market: "Charlotte",
      submarket: "Plaza Midwood",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "active",
      statusLabel: "Active",
      sizeLabel: "~0.66 acres",
      image: "assets/images/portfolio/central-ave/card.jpg",
      summary: "Commercial redevelopment site in Plaza Midwood.",
      acquired: "2016-01",
      lat: 35.2204,
      lng: -80.8042,
      mx: 40,
      my: 45,
    },
    {
      slug: "2422-sugar-creek",
      name: "2422 W Sugar Creek",
      market: "Charlotte",
      submarket: "Derita",
      state: "NC",
      strategy: "Redevelopment",
      statusGroup: "completed",
      statusLabel: "Completed · Sold Dec 2021",
      sizeLabel: "6,000 SF",
      image: "assets/images/portfolio/2422-sugar-creek.jpg",
      summary: "Former print shop converted to retail shell and leased to a credit medical tenant.",
      acquired: "2019-09",
      lat: 35.2741,
      lng: -80.7948,
      mx: 37,
      my: 39,
    },
  ];

  function qs(sel, root) {
    return (root || document).querySelector(sel);
  }
  function qsa(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  function statusMatch(p, filter) {
    if (!filter || filter === "all") return true;
    if (filter === "active") return p.statusGroup === "active";
    if (filter === "reno") return p.statusGroup === "reno" || p.statusGroup === "leaseup";
    if (filter === "completed") return p.statusGroup === "completed";
    return true;
  }

  function initExplorer() {
    var root = qs("[data-portfolio-explorer]");
    if (!root) return;

    var prefix = root.getAttribute("data-asset-prefix") || "";
    var data = window.IDLEWOOD_PORTFOLIO.slice();
    var state = { status: "all", strategy: "all", market: "all", q: "", view: "grid" };

    var grid = qs("[data-portfolio-grid]", root);
    var tableBody = qs("[data-portfolio-table-body]", root);
    var countEl = qs("[data-portfolio-count]", root);
    var emptyEl = qs("[data-portfolio-empty]", root);
    var mapSvg = qs("[data-carolinas-map]", root);

    function filtered() {
      return data.filter(function (p) {
        if (!statusMatch(p, state.status)) return false;
        if (state.strategy !== "all" && p.strategy !== state.strategy) return false;
        if (state.market !== "all" && p.market !== state.market) return false;
        if (state.q) {
          var hay = (p.name + " " + p.market + " " + p.submarket + " " + p.summary).toLowerCase();
          if (hay.indexOf(state.q) === -1) return false;
        }
        return true;
      });
    }

    function cardHtml(p) {
      var img = prefix + p.image;
      var href = prefix + "portfolio/" + p.slug + ".html";
      return (
        '<a href="' +
        href +
        '" data-slug="' +
        p.slug +
        '" class="portfolio-card block bg-white overflow-hidden shadow-md hover:shadow-xl transition-shadow group border border-gray-100">' +
        '<div class="h-56 bg-gray-900 relative overflow-hidden">' +
        '<img src="' +
        img +
        '" alt="' +
        p.name +
        '" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300">' +
        "</div>" +
        '<div class="p-5">' +
        '<div class="flex flex-wrap gap-2 mb-3">' +
        '<span class="text-xs px-2.5 py-1 bg-gold-500/10 text-gold-600 font-semibold">' +
        p.market +
        "</span>" +
        '<span class="text-xs px-2.5 py-1 bg-gray-900 text-white font-semibold">' +
        p.statusLabel +
        "</span>" +
        "</div>" +
        '<h3 class="text-lg font-display font-semibold text-gray-900 group-hover:text-gold-600 transition-colors">' +
        p.name +
        "</h3>" +
        '<p class="mt-2 text-sm text-gray-600 line-clamp-2">' +
        p.summary +
        "</p>" +
        '<p class="mt-3 text-xs text-gray-500">' +
        p.sizeLabel +
        " · " +
        p.strategy +
        "</p>" +
        "</div></a>"
      );
    }

    function rowHtml(p) {
      var href = prefix + "portfolio/" + p.slug + ".html";
      return (
        '<tr data-slug="' +
        p.slug +
        '" class="border-b border-gray-100 hover:bg-gray-50">' +
        '<td class="py-3 pr-4"><a class="font-semibold text-gray-900 hover:text-gold-600" href="' +
        href +
        '">' +
        p.name +
        "</a></td>" +
        '<td class="py-3 pr-4 text-sm text-gray-600">' +
        p.market +
        "</td>" +
        '<td class="py-3 pr-4 text-sm text-gray-600">' +
        p.strategy +
        "</td>" +
        '<td class="py-3 pr-4 text-sm text-gray-600">' +
        p.sizeLabel +
        "</td>" +
        '<td class="py-3 text-sm text-gray-600">' +
        p.statusLabel +
        "</td></tr>"
      );
    }

    function syncMap(list) {
      var slugSet = {};
      list.forEach(function (p) {
        slugSet[p.slug] = true;
      });
      if (window.IdlewoodMap && typeof window.IdlewoodMap.filter === "function") {
        window.IdlewoodMap.filter(function (p) {
          return !!slugSet[p.slug];
        });
      }
      if (!mapSvg) return;
      qsa("[data-map-marker]", mapSvg).forEach(function (m) {
        var slug = m.getAttribute("data-map-marker");
        var on = !!slugSet[slug];
        m.style.opacity = on ? "1" : "0.2";
        m.style.pointerEvents = on ? "auto" : "none";
      });
    }

    function render() {
      var list = filtered();
      if (countEl) countEl.textContent = String(list.length);
      if (emptyEl) emptyEl.classList.toggle("hidden", list.length > 0);

      if (grid) {
        grid.innerHTML = list.map(cardHtml).join("");
        grid.classList.toggle("hidden", state.view !== "grid");
      }
      if (tableBody) {
        tableBody.innerHTML = list.map(rowHtml).join("");
        var tableWrap = qs("[data-portfolio-table]", root);
        if (tableWrap) tableWrap.classList.toggle("hidden", state.view !== "table");
      }
      syncMap(list);
      syncUrl();
    }

    function syncUrl() {
      if (!history.replaceState) return;
      var params = new URLSearchParams();
      if (state.status !== "all") params.set("status", state.status);
      if (state.strategy !== "all") params.set("strategy", state.strategy);
      if (state.market !== "all") params.set("market", state.market);
      if (state.q) params.set("q", state.q);
      if (state.view !== "grid") params.set("view", state.view);
      var qsStr = params.toString();
      var url = location.pathname + (qsStr ? "?" + qsStr : "") + location.hash;
      history.replaceState(null, "", url);
    }

    function setChipActive(group, value) {
      qsa("[data-filter-" + group + "]", root).forEach(function (btn) {
        var on = btn.getAttribute("data-filter-" + group) === value;
        btn.classList.toggle("bg-gray-900", on);
        btn.classList.toggle("text-white", on);
        btn.classList.toggle("bg-white", !on);
        btn.classList.toggle("text-gray-700", !on);
        btn.classList.toggle("border-gray-900", on);
        btn.classList.toggle("border-gray-200", !on);
      });
    }

    qsa("[data-filter-status]", root).forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.status = btn.getAttribute("data-filter-status");
        setChipActive("status", state.status);
        render();
      });
    });
    qsa("[data-filter-strategy]", root).forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.strategy = btn.getAttribute("data-filter-strategy");
        setChipActive("strategy", state.strategy);
        render();
      });
    });
    qsa("[data-filter-market]", root).forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.market = btn.getAttribute("data-filter-market");
        setChipActive("market", state.market);
        render();
      });
    });

    var search = qs("[data-portfolio-search]", root);
    if (search) {
      search.addEventListener("input", function () {
        state.q = (search.value || "").trim().toLowerCase();
        render();
      });
    }

    qsa("[data-view]", root).forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.view = btn.getAttribute("data-view");
        qsa("[data-view]", root).forEach(function (b) {
          var on = b.getAttribute("data-view") === state.view;
          b.classList.toggle("bg-gray-900", on);
          b.classList.toggle("text-white", on);
          b.classList.toggle("bg-white", !on);
        });
        render();
      });
    });

    if (mapSvg) {
      data.forEach(function (p) {
        var g = document.createElementNS("http://www.w3.org/2000/svg", "g");
        g.setAttribute("class", "map-marker" + (p.statusGroup === "completed" ? " is-completed" : p.statusGroup === "reno" || p.statusGroup === "leaseup" ? " is-reno" : ""));
        g.setAttribute("data-map-marker", p.slug);
        g.setAttribute("tabindex", "0");
        g.setAttribute("role", "link");
        g.setAttribute("aria-label", p.name);
        var cx = p.mx;
        var cy = p.my;
        g.innerHTML =
          '<circle class="marker-dot" cx="' +
          cx +
          '" cy="' +
          cy +
          '" r="2.2"></circle>' +
          '<g class="map-tooltip">' +
          '<rect x="' +
          (cx + 3) +
          '" y="' +
          (cy - 6) +
          '" width="' +
          Math.min(42, p.name.length * 2.2 + 6) +
          '" height="8" rx="1" fill="#111827" opacity="0.92"></rect>' +
          '<text x="' +
          (cx + 5) +
          '" y="' +
          (cy - 0.8) +
          '" fill="#fff" font-size="3.2" font-family="Inter, sans-serif">' +
          p.name.replace(/'/g, "&apos;") +
          "</text></g>";
        g.addEventListener("click", function () {
          location.href = prefix + "portfolio/" + p.slug + ".html";
        });
        g.addEventListener("keydown", function (e) {
          if (e.key === "Enter" || e.key === " ") {
            e.preventDefault();
            location.href = prefix + "portfolio/" + p.slug + ".html";
          }
        });
        g.addEventListener("mouseenter", function () {
          var card = qs('[data-slug="' + p.slug + '"]', root);
          if (card) card.classList.add("ring-2", "ring-gold-500");
          g.classList.add("is-active");
        });
        g.addEventListener("mouseleave", function () {
          var card = qs('[data-slug="' + p.slug + '"]', root);
          if (card) card.classList.remove("ring-2", "ring-gold-500");
          g.classList.remove("is-active");
        });
        mapSvg.appendChild(g);
      });
    }

    /* hydrate from URL */
    try {
      var params = new URLSearchParams(location.search);
      if (params.get("status")) state.status = params.get("status");
      if (params.get("strategy")) state.strategy = params.get("strategy");
      if (params.get("market")) state.market = params.get("market");
      if (params.get("q")) {
        state.q = params.get("q").toLowerCase();
        if (search) search.value = params.get("q");
      }
      if (params.get("view")) state.view = params.get("view");
      setChipActive("status", state.status);
      setChipActive("strategy", state.strategy);
      setChipActive("market", state.market);
    } catch (err) {}

    render();
  }

  /* Home footprint teaser — highlight markers */
  function initFootprintTeaser() {
    var map = qs("[data-footprint-teaser]");
    if (!map) return;
    var prefix = map.getAttribute("data-asset-prefix") || "";
    window.IDLEWOOD_PORTFOLIO.forEach(function (p) {
      if (p.statusGroup === "completed") return;
      var g = document.createElementNS("http://www.w3.org/2000/svg", "a");
      g.setAttribute("href", prefix + "portfolio/" + p.slug + ".html");
      g.setAttribute("class", "map-marker");
      g.setAttribute("aria-label", p.name);
      g.innerHTML =
        '<circle class="marker-dot" cx="' +
        p.mx +
        '" cy="' +
        p.my +
        '" r="2.4"></circle>';
      map.appendChild(g);
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initExplorer();
    initFootprintTeaser();
  });
})();
