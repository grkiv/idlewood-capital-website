/**
 * Idlewood Capital — interactive Leaflet portfolio map
 * Requires Leaflet CSS/JS loaded before this file.
 * Uses window.IDLEWOOD_PORTFOLIO from portfolio.js when available.
 */
(function () {
  "use strict";

  var DEFAULT_PROPS = [
    { slug: "2025-north-davidson", name: "2025 North Davidson", market: "Charlotte", statusLabel: "Under Renovation", lat: 35.2485, lng: -80.8058 },
    { slug: "south-union-shopping-center", name: "South Union Shopping Center", market: "Concord", statusLabel: "Under Renovation", lat: 35.4089, lng: -80.5812 },
    { slug: "lawyers-square", name: "Lawyer's Square", market: "Mint Hill", statusLabel: "Active · 100% Occupied", lat: 35.1796, lng: -80.6473 },
    { slug: "8910-south-tryon", name: "8910 South Tryon", market: "Charlotte", statusLabel: "Active · Fully Leased", lat: 35.1392, lng: -80.9215 },
    { slug: "derita-plaza", name: "Derita Plaza", market: "Charlotte", statusLabel: "Active · Lease-Up", lat: 35.2794, lng: -80.7981 },
    { slug: "2710-gervais", name: "2710 Gervais Street", market: "Columbia, SC", statusLabel: "Active · 100% Leased", lat: 34.0007, lng: -81.0012 },
    { slug: "noda-tryon-land", name: "NoDa Tryon Land", market: "Charlotte", statusLabel: "Active", lat: 35.2462, lng: -80.8104 },
    { slug: "monroe-road", name: "Monroe Road", market: "Charlotte", statusLabel: "Active · 100% Occupied", lat: 35.2018, lng: -80.7824 },
    { slug: "city-green", name: "City Green", market: "Charlotte", statusLabel: "Active · 100% Leased", lat: 35.2271, lng: -80.8431 },
    { slug: "central-ave", name: "Central Avenue", market: "Charlotte", statusLabel: "Active", lat: 35.2204, lng: -80.8042 },
    { slug: "2422-sugar-creek", name: "2422 W Sugar Creek", market: "Charlotte", statusLabel: "Completed · Sold Dec 2021", lat: 35.2741, lng: -80.7948, statusGroup: "completed" },
  ];

  function props() {
    if (window.IDLEWOOD_PORTFOLIO && window.IDLEWOOD_PORTFOLIO.length) {
      return window.IDLEWOOD_PORTFOLIO.map(function (p) {
        return {
          slug: p.slug,
          name: p.name,
          market: p.market,
          statusLabel: p.statusLabel,
          statusGroup: p.statusGroup,
          strategy: p.strategy,
          lat: p.lat,
          lng: p.lng,
        };
      });
    }
    return DEFAULT_PROPS;
  }

  function pinIcon(completed) {
    var fill = completed ? "#6b7280" : "#111827";
    var stroke = "#c5a572";
    var svg =
      '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="40" viewBox="0 0 28 40">' +
      '<path fill="' + fill + '" stroke="' + stroke + '" stroke-width="2" d="M14 1C7.4 1 2 6.4 2 13c0 9.5 12 25 12 25s12-15.5 12-25C26 6.4 20.6 1 14 1z"/>' +
      '<circle cx="14" cy="13" r="4.5" fill="' + stroke + '"/>' +
      "</svg>";
    return L.divIcon({
      className: "idlewood-pin",
      html: svg,
      iconSize: [28, 40],
      iconAnchor: [14, 40],
      popupAnchor: [0, -36],
    });
  }

  function hrefFor(slug, prefix) {
    return prefix + "portfolio/" + slug + ".html";
  }

  function initMap(el) {
    if (!window.L || !el) return null;
    var prefix = el.getAttribute("data-asset-prefix") || "";
    var map = L.map(el, {
      scrollWheelZoom: false,
      zoomControl: true,
    });
    L.tileLayer("https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png", {
      attribution:
        '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>',
      subdomains: "abcd",
      maxZoom: 19,
    }).addTo(map);

    var markers = {};
    var group = L.featureGroup();
    props().forEach(function (p) {
      if (typeof p.lat !== "number" || typeof p.lng !== "number") return;
      var m = L.marker([p.lat, p.lng], {
        icon: pinIcon(p.statusGroup === "completed"),
        title: p.name,
      });
      m.bindTooltip(p.name, { direction: "top", offset: [0, -30] });
      m.bindPopup(
        '<div class="idlewood-map-popup">' +
          "<strong>" +
          p.name +
          "</strong>" +
          '<p class="meta">' +
          p.market +
          " · " +
          p.statusLabel +
          "</p>" +
          '<a href="' +
          hrefFor(p.slug, prefix) +
          '">View Property →</a>' +
          "</div>"
      );
      m._idlewoodSlug = p.slug;
      markers[p.slug] = m;
      group.addLayer(m);
    });
    group.addTo(map);
    if (group.getLayers().length) {
      map.fitBounds(group.getBounds().pad(0.18));
    } else {
      map.setView([35.2, -80.8], 8);
    }

    // Mobile: enable scroll zoom after focus
    map.on("click", function () {
      map.scrollWheelZoom.enable();
    });

    return { map: map, markers: markers, group: group };
  }

  function statusMatch(p, filter) {
    if (!filter || filter === "all") return true;
    if (filter === "active") return p.statusGroup === "active";
    if (filter === "reno") return p.statusGroup === "reno" || p.statusGroup === "leaseup";
    if (filter === "completed") return p.statusGroup === "completed";
    return true;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var els = document.querySelectorAll("[data-leaflet-map]");
    if (!els.length) return;

    var instances = [];
    Array.prototype.forEach.call(els, function (el) {
      var inst = initMap(el);
      if (inst) {
        inst.el = el;
        instances.push(inst);
        // expose for portfolio filters
        el._idlewoodMap = inst;
      }
    });

    window.IdlewoodMap = {
      filter: function (predicate) {
        var list = props();
        instances.forEach(function (inst) {
          var visible = [];
          list.forEach(function (p) {
            var m = inst.markers[p.slug];
            if (!m) return;
            var on = predicate(p);
            if (on) {
              if (!inst.map.hasLayer(m)) m.addTo(inst.map);
              visible.push(m);
            } else {
              if (inst.map.hasLayer(m)) inst.map.removeLayer(m);
            }
          });
          if (visible.length) {
            var fg = L.featureGroup(visible);
            inst.map.fitBounds(fg.getBounds().pad(0.2));
          }
        });
      },
      statusMatch: statusMatch,
      props: props,
    };

    // Invalidate size after layout
    setTimeout(function () {
      instances.forEach(function (inst) {
        inst.map.invalidateSize();
      });
    }, 200);
  });
})();
