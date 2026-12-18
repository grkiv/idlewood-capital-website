/**
 * Idlewood Capital — "Does Your Deal Fit?" quick-check
 * Instant verdict + optional prefill of deal submission form
 */
(function () {
  "use strict";

  var CORE = ["NC", "SC", "VA", "GA", "TN"];
  var SUNBELT = ["FL", "TX"];
  var TYPES = ["neighborhood", "community", "strip"];
  var EXCLUDED = ["mall", "stnl", "office", "industrial", "multifamily"];

  function qs(sel, root) {
    return (root || document).querySelector(sel);
  }

  function verdict(type, sf, state, price) {
    var reasons = [];
    var score = 0;

    if (EXCLUDED.indexOf(type) !== -1) {
      return {
        level: "outside",
        title: "Outside our current focus",
        detail:
          "Idlewood focuses on multi-tenant neighborhood, community, and strip retail — not malls, typical single-tenant net lease, standalone office, industrial, or multifamily. Every opportunity still receives a personal review.",
      };
    }

    if (TYPES.indexOf(type) !== -1) {
      score += 2;
      reasons.push("Property type aligns with our multi-tenant retail buy box.");
    } else {
      reasons.push("Property type is unclear relative to our neighborhood/community/strip focus.");
    }

    if (sf >= 10000) {
      score += 2;
      reasons.push("Size meets our 10,000+ SF preference.");
    } else if (sf > 0) {
      reasons.push("Size is below our typical 10,000+ SF preference.");
    }

    if (CORE.indexOf(state) !== -1) {
      score += 2;
      reasons.push("Located in our core Southeast footprint.");
    } else if (SUNBELT.indexOf(state) !== -1) {
      score += 1;
      reasons.push("Located in our broader Sunbelt target geography.");
    } else if (state) {
      reasons.push("Geography is outside our current Carolinas / Southeast / Sunbelt focus.");
    }

    if (price > 0 && price <= 30000000) {
      score += 1;
      reasons.push("Indicative price is within our up-to-$30,000,000 range.");
    } else if (price > 30000000) {
      reasons.push("Indicative price is above our typical up-to-$30,000,000 range.");
    }

    if (score >= 5) {
      return {
        level: "fit",
        title: "Looks like a fit",
        detail: reasons.join(" ") + " Every opportunity receives a personal principal review.",
      };
    }
    if (score >= 3) {
      return {
        level: "maybe",
        title: "May be a fit",
        detail: reasons.join(" ") + " We still welcome a brief submission for principal review.",
      };
    }
    return {
      level: "outside",
      title: "Outside our current focus",
      detail: reasons.join(" ") + " Feel free to send details anyway — we review opportunities personally.",
    };
  }

  function prefill(form, values, result) {
    if (!form) return;
    var msg = qs('[name="message"]', form);
    var lines = [
      "Deal Fit Quick-Check: " + result.title,
      "Property type: " + (values.typeLabel || values.type),
      "Size (SF): " + (values.sf || "—"),
      "State: " + (values.state || "—"),
      "Indicative price: " + (values.priceLabel || "—"),
    ];
    if (msg) {
      var existing = (msg.value || "").trim();
      var block = lines.join("\n");
      msg.value = existing ? block + "\n\n" + existing : block;
    }
    var addr = qs('[data-pack="Property address"]', form) || qs('[name="propertyAddress"]', form);
    if (addr && values.hint) addr.value = values.hint;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var widget = qs("[data-deal-fit]");
    if (!widget) return;

    var out = qs("[data-deal-fit-result]", widget);
    var form = qs(widget.getAttribute("data-deal-fit-form") || "#deal-submission-form");

    widget.addEventListener("submit", function (e) {
      e.preventDefault();
      var type = (qs('[name="fitType"]', widget) || {}).value || "";
      var sf = parseFloat((qs('[name="fitSf"]', widget) || {}).value || "0") || 0;
      var state = (qs('[name="fitState"]', widget) || {}).value || "";
      var priceRaw = (qs('[name="fitPrice"]', widget) || {}).value || "";
      var price = parseFloat(String(priceRaw).replace(/[$,]/g, "")) || 0;
      var typeEl = qs('[name="fitType"]', widget);
      var typeLabel = typeEl && typeEl.options[typeEl.selectedIndex] ? typeEl.options[typeEl.selectedIndex].text : type;

      var result = verdict(type, sf, state, price);
      if (out) {
        var color =
          result.level === "fit"
            ? "border-green-600 bg-green-50"
            : result.level === "maybe"
              ? "border-amber-500 bg-amber-50"
              : "border-gray-400 bg-gray-50";
        out.className = "deal-fit-verdict mt-6 p-5 " + color;
        out.innerHTML =
          "<p class=\"font-display text-xl font-semibold text-gray-900\">" +
          result.title +
          "</p><p class=\"mt-2 text-sm text-gray-700 leading-relaxed\">" +
          result.detail +
          "</p>";
        out.removeAttribute("hidden");
      }

      prefill(form, {
        type: type,
        typeLabel: typeLabel,
        sf: sf || "",
        state: state,
        price: price,
        priceLabel: priceRaw,
      }, result);

      if (form) {
        form.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
  });
})();
