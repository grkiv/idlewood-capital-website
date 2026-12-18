#!/usr/bin/env python3
"""Regenerate key pages for refinement round 2."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_expansion import (
    head,
    nav,
    footer,
    scripts_end,
    page_hero,
    form_fields,
    southeast_map_svg,
    KORNEGAY_ATTR,
    write,
)

LEAFLET = """
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
"""


def per_block(problem: str, execution: str, result: str) -> str:
    return f"""
                <div class="per-grid mt-6">
                  <div class="per-card border border-gray-200 p-5 bg-white"><h4>Problem</h4><p class="text-sm text-gray-700 leading-relaxed">{problem}</p></div>
                  <div class="per-card border border-gray-200 p-5 bg-white"><h4>Execution</h4><p class="text-sm text-gray-700 leading-relaxed">{execution}</p></div>
                  <div class="per-card border border-gray-200 p-5 bg-white"><h4>Result</h4><p class="text-sm text-gray-700 leading-relaxed">{result}</p></div>
                </div>"""


def slider(before: str, after: str, bl: str, al: str, balt: str, aalt: str) -> str:
    return f"""
                <div class="compare-slider aspect-[16/9] max-h-[520px]" aria-label="{bl} / {al} slider">
                    <img src="{after}" alt="{aalt}" width="1600" height="900">
                    <div class="compare-after"><img src="{before}" alt="{balt}" width="1600" height="900"></div>
                    <div class="compare-handle" aria-hidden="true"></div>
                    <span class="compare-label compare-label--before">{bl}</span>
                    <span class="compare-label compare-label--after">{al}</span>
                </div>"""


def gen_index() -> None:
    p = ""
    html = head(
        "Idlewood Capital | Relationship-Driven Retail Investing in the Carolinas",
        "Idlewood Capital owns and manages neighborhood, community, and strip retail across the Carolinas and Southeast.",
        "/",
        p,
        extra=LEAFLET,
    )
    html += nav(p, "home")
    html += f"""
<section class="page-hero min-h-[88vh] flex items-center pt-24 pb-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
    <div class="max-w-4xl" data-reveal>
      <img src="assets/images/logo.svg" alt="Idlewood Capital" class="h-16 w-auto mb-8 brightness-0 invert opacity-90">
      <p class="text-gold-500 text-sm font-semibold tracking-[0.2em] uppercase mb-4">Idlewood Capital</p>
      <h1 class="font-display text-4xl sm:text-5xl md:text-6xl font-bold text-white leading-tight">Relationship-driven retail investing in the Carolinas.</h1>
      <p class="mt-6 text-lg sm:text-xl text-gray-300 max-w-2xl leading-relaxed">We own and manage neighborhood, community, and strip retail across the Carolinas and Southeast.</p>
      <div class="mt-10 flex flex-wrap gap-4">
        <a href="portfolio.html" class="inline-flex px-7 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold">View Portfolio</a>
        <a href="investors.html" class="inline-flex px-7 py-3 border border-white/30 text-white font-semibold hover:border-gold-500 hover:text-gold-500">Partner With Us</a>
      </div>
    </div>
  </div>
</section>

<section class="section-cream py-16 border-b border-gray-200">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6" data-reveal>
      <a href="investors.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500"><p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Equity</p><h2 class="font-display text-xl font-semibold group-hover:text-gold-600">For Equity Investors</h2><p class="mt-3 text-sm text-gray-600">Connect with our team about Idlewood's Carolinas retail platform.</p></a>
      <a href="acquisitions.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500"><p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Acquisitions</p><h2 class="font-display text-xl font-semibold group-hover:text-gold-600">For Brokers &amp; Sellers</h2><p class="mt-3 text-sm text-gray-600">Review our buy box and submit neighborhood retail opportunities.</p></a>
      <a href="leasing.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500"><p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Leasing</p><h2 class="font-display text-xl font-semibold group-hover:text-gold-600">For Retail Tenants</h2><p class="mt-3 text-sm text-gray-600">Inquire about availability across Idlewood centers.</p></a>
      <a href="portfolio.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500"><p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Portfolio</p><h2 class="font-display text-xl font-semibold group-hover:text-gold-600">Explore Portfolio</h2><p class="mt-3 text-sm text-gray-600">Filter active assets, renovations, and completed work.</p></a>
    </div>
  </div>
</section>

<section class="py-14 bg-gray-900 text-white">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-2 lg:grid-cols-4 gap-8 text-center" data-reveal>
      <div><p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">10</p><p class="mt-2 text-sm text-gray-300">Active Properties</p></div>
      <div><p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">220,000+</p><p class="mt-2 text-sm text-gray-300">SF Owned Retail</p></div>
      <div><p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">2</p><p class="mt-2 text-sm text-gray-300">Carolinas Metros</p></div>
      <div><p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">2016</p><p class="mt-2 text-sm text-gray-300">Investing Since</p></div>
    </div>
  </div>
</section>

<section class="section-soft py-20">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl mb-12" data-reveal>
      <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Two Strategies</p>
      <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Value-Add and Redevelopment</h2>
      <p class="mt-4 text-lg text-gray-600">One asset class — multi-tenant neighborhood, community, and strip retail — executed through two complementary approaches.</p>
    </div>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <div class="border-t-4 border-gold-500 bg-white p-8 shadow-sm">
        <h3 class="font-display text-2xl font-semibold">Value-Add</h3>
        <p class="mt-4 text-gray-700 leading-relaxed">Buy at a disciplined basis with stable in-place cash flow, then pursue mark-to-market leasing and operational upside through thoughtful repositioning.</p>
      </div>
      <div class="border-t-4 border-gray-900 bg-white p-8 shadow-sm">
        <h3 class="font-display text-2xl font-semibold">Redevelopment / Adaptive Reuse</h3>
        <p class="mt-4 text-gray-700 leading-relaxed">Redevelop and reposition existing properties — including adaptive reuse that converts buildings to retail — for stronger neighborhood centers.</p>
      </div>
    </div>
    <p class="mt-8"><a href="strategy.html" class="text-gold-600 font-semibold">Read the investment playbook →</a></p>
  </div>
</section>

<section class="py-20 bg-gray-50" data-compare-showcase>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl mb-10" data-reveal>
      <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Flagship Case Studies</p>
      <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Problem → Execution → Result</h2>
      <p class="mt-4 text-lg text-gray-600">Interactive transformations with verified, public-safe outcomes.</p>
    </div>
    <div class="flex flex-wrap gap-2 mb-8" role="tablist">
      <button type="button" data-compare-tab="gervais" class="px-4 py-2 text-sm font-semibold border bg-gray-900 text-white">2710 Gervais</button>
      <button type="button" data-compare-tab="lawyers" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">Lawyer's Square</button>
      <button type="button" data-compare-tab="union" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">South Union</button>
      <button type="button" data-compare-tab="monroe" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">Monroe Road</button>
      <button type="button" data-compare-tab="sugar" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">2422 Sugar Creek</button>
    </div>
    <div data-compare-panel="gervais" class="hidden">
      {slider("assets/images/portfolio/2710-gervais/before.jpg","assets/images/portfolio/2710-gervais/after.jpg","Before","After","Pre-renovation","Renovated facade")}
      {per_block("Aging neighborhood retail on Columbia's Gervais Street corridor needed a full base-building reset to compete as Class A space.","2025–2026 renovation with new facade and storefronts, roof, patio, parking, sprinklers, and building systems; leasing with Trinity Partners.","Fully repositioned and 100% leased across Salons by JC, Melrose Market, and JetSet Pilates (coming soon).")}
      <p class="mt-4"><a class="text-gold-600 font-semibold" href="portfolio/2710-gervais.html">View property →</a></p>
    </div>
    <div data-compare-panel="lawyers" class="hidden">
      <img src="assets/images/portfolio/lawyers-square.jpg" alt="Lawyer's Square" class="w-full max-h-[420px] object-cover rounded-xl shadow-md">
      {per_block("Mint Hill needed a well-located anchored neighborhood center under stable ownership.","Acquired February 2026 as a 54,225 SF anchored retail center with a curated 14-tenant lineup.","Active and 100% occupied — a stabilized Carolinas hold in Idlewood's portfolio.")}
      <p class="mt-4"><a class="text-gold-600 font-semibold" href="portfolio/lawyers-square.html">View property →</a></p>
    </div>
    <div data-compare-panel="union" class="hidden">
      {slider("assets/images/portfolio/south-union-shopping-center/south-union-today-aerial.jpg","assets/images/news/south-union-1.jpg","Today","Vision","Today aerial","Conceptual rendering")}
      <p class="mt-3 text-sm text-gray-500 text-center">Conceptual rendering of the planned facade renovation.</p>
      {per_block("Food Lion-anchored Concord center required a complete facade renovation while keeping the grocer open.","July 2026 joint venture with Morgan Company; facade refresh designed by Little Diversified Architectural Consulting; construction expected Q1 2027.","Active redevelopment underway with Food Lion remaining open through construction.")}
      <p class="mt-4"><a class="text-gold-600 font-semibold" href="portfolio/south-union-shopping-center.html">View property →</a></p>
    </div>
    <div data-compare-panel="monroe" class="hidden">
      {slider("assets/images/portfolio/monroe-road/monroe-road-before.jpg","assets/images/portfolio/monroe-road/monroe-road-after.jpg","Before","After","Before","After")}
      {per_block("Oakhurst neighborhood retail needed a two-phase redevelopment to modernize the center.","Acquired September 2020; completed multi-phase renovation and leasing into a six-tenant lineup.","Active and 100% occupied neighborhood retail on Monroe Road.")}
      <p class="mt-4 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
      <p class="mt-2"><a class="text-gold-600 font-semibold" href="portfolio/monroe-road.html">View property →</a></p>
    </div>
    <div data-compare-panel="sugar" class="hidden">
      {slider("assets/images/portfolio/2422-sugar-creek/2422-sugar-creek-before.jpg","assets/images/portfolio/2422-sugar-creek/2422-sugar-creek-after.jpg","Before","After","Before","After")}
      {per_block("A 6,000 SF former print shop in Derita was obsolete for modern neighborhood retail use.","Converted to a retail shell and leased to a credit medical tenant (Wellpath Community Care).","Completed exit — sold December 2021.")}
      <p class="mt-4 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
      <p class="mt-2"><a class="text-gold-600 font-semibold" href="portfolio/2422-sugar-creek.html">View property →</a></p>
    </div>
  </div>
</section>

<section class="py-20 bg-white">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex flex-wrap items-end justify-between gap-4 mb-10">
      <div><p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Featured Portfolio</p><h2 class="font-display text-3xl md:text-4xl font-bold">Recent Carolinas Assets</h2></div>
      <div class="flex gap-4 text-sm font-semibold"><a href="portfolio.html" class="text-gold-600">Explore all properties →</a><a href="leasing.html" class="text-gray-500 hover:text-gold-600">Leasing</a></div>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      <a href="portfolio/2025-north-davidson.html" class="block border border-gray-100 overflow-hidden hover:border-gold-500"><img src="assets/images/news/noda-davidson-rendering.webp" class="h-48 w-full object-cover" loading="lazy" alt="2025 North Davidson"><div class="p-5"><p class="text-xs text-gold-600 font-semibold">Charlotte · NoDa</p><h3 class="mt-1 font-display text-lg font-semibold">2025 North Davidson</h3></div></a>
      <a href="portfolio/south-union-shopping-center.html" class="block border border-gray-100 overflow-hidden hover:border-gold-500"><img src="assets/images/portfolio/south-union.jpg" class="h-48 w-full object-cover" loading="lazy" alt="South Union"><div class="p-5"><p class="text-xs text-gold-600 font-semibold">Concord</p><h3 class="mt-1 font-display text-lg font-semibold">South Union Shopping Center</h3></div></a>
      <a href="portfolio/lawyers-square.html" class="block border border-gray-100 overflow-hidden hover:border-gold-500"><img src="assets/images/portfolio/lawyers-square.jpg" class="h-48 w-full object-cover" loading="lazy" alt="Lawyer's Square"><div class="p-5"><p class="text-xs text-gold-600 font-semibold">Mint Hill</p><h3 class="mt-1 font-display text-lg font-semibold">Lawyer's Square</h3></div></a>
      <a href="portfolio/2710-gervais.html" class="block border border-gray-100 overflow-hidden hover:border-gold-500"><img src="assets/images/portfolio/2710-gervais.jpg" class="h-48 w-full object-cover" loading="lazy" alt="2710 Gervais"><div class="p-5"><p class="text-xs text-gold-600 font-semibold">Columbia, SC</p><h3 class="mt-1 font-display text-lg font-semibold">2710 Gervais Street</h3></div></a>
    </div>
  </div>
</section>

<section class="py-16 bg-gray-900 text-white">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <p class="text-gold-500 text-sm font-semibold tracking-wider uppercase mb-2">Market Context · Q3 2026</p>
    <h2 class="font-display text-3xl font-bold mb-8">Carolinas &amp; Southeast Tailwinds</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="border border-white/10 p-6"><p class="text-3xl font-display font-bold text-gold-500">3.3%</p><p class="mt-2 text-sm text-gray-300">Charlotte MSA retail vacancy</p><p class="mt-3 text-xs text-gray-500">Matthews Q3 2026 · $27.18/SF asking · 6.87% avg cap rate</p></div>
      <div class="border border-white/10 p-6"><p class="text-3xl font-display font-bold text-gold-500">4.8%</p><p class="mt-2 text-sm text-gray-300">U.S. retail availability</p><p class="mt-3 text-xs text-gray-500">CBRE Q3 2026 · 9.6M SF positive net absorption</p></div>
      <div class="border border-white/10 p-6"><p class="text-3xl font-display font-bold text-gold-500">60%</p><p class="mt-2 text-sm text-gray-300">SE multi-tenant volume from private buyers</p><p class="mt-3 text-xs text-gray-500">Northmarq Q3 2026 · SE avg cap rate 6.92%</p></div>
    </div>
    <p class="mt-6 text-sm text-gray-400">Harris Teeter announced ~$253M in Charlotte-area store modernization (Charlotte Business Journal, Dec 7, 2026). <a href="strategy.html" class="text-gold-500 font-semibold">More on strategy →</a></p>
  </div>
</section>

<section class="section-cream py-20">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="mb-8" data-reveal>
      <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Footprint</p>
      <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Carolinas Portfolio Map</h2>
      <p class="mt-4 text-gray-600 max-w-2xl">Interactive map of all portfolio assets across Greater Charlotte and Columbia, SC.</p>
      <a href="portfolio.html" class="inline-block mt-4 text-gold-600 font-semibold">Open the Portfolio Explorer →</a>
    </div>
    <div data-leaflet-map data-asset-prefix="" class="leaflet-map shadow-sm border border-gray-200" role="region" aria-label="Idlewood Carolinas portfolio map"></div>
  </div>
</section>

<section class="py-20 bg-white">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex flex-wrap items-end justify-between gap-4 mb-10">
      <div><p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">News</p><h2 class="font-display text-3xl md:text-4xl font-bold">Latest Milestones</h2></div>
      <a href="news.html" class="text-gold-600 font-semibold text-sm">All news →</a>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <a href="news/noda-north-davidson-retail.html" class="block border border-gray-100 hover:border-gold-500"><img src="assets/images/news/noda-davidson-rendering.webp" class="h-44 w-full object-cover" loading="lazy" alt=""><div class="p-5"><p class="text-xs text-gray-500">October 2026</p><h3 class="mt-2 font-display text-lg font-semibold">NoDa warehouse adaptive reuse</h3></div></a>
      <a href="news/south-union-acquisition.html" class="block border border-gray-100 hover:border-gold-500"><img src="assets/images/news/south-union-1.jpg" class="h-44 w-full object-cover" loading="lazy" alt=""><div class="p-5"><p class="text-xs text-gray-500">August 2026</p><h3 class="mt-2 font-display text-lg font-semibold">South Union Shopping Center acquisition</h3></div></a>
      <a href="news/2710-gervais-redevelopment-complete.html" class="block border border-gray-100 hover:border-gold-500"><img src="assets/images/portfolio/2710-gervais.jpg" class="h-44 w-full object-cover" loading="lazy" alt=""><div class="p-5"><p class="text-xs text-gray-500">2026</p><h3 class="mt-2 font-display text-lg font-semibold">2710 Gervais redevelopment complete</h3></div></a>
    </div>
  </div>
</section>

<section id="contact" class="py-20 bg-gray-50">
  <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
    <h2 class="font-display text-3xl md:text-4xl font-bold">Connect With Our Team</h2>
    <p class="mt-4 text-gray-600">211 East Blvd., Charlotte, NC 28203 · <a class="text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a></p>
    <form data-contact-form class="mt-8 bg-white border border-gray-100 p-6 sm:p-8" action="/api/contact" method="post">
      <div class="mb-4"><label class="block text-sm font-medium mb-1" for="inquiryTypeHome">Inquiry Type</label>
      <select id="inquiryTypeHome" name="inquiryType" class="w-full border border-gray-300 px-3 py-2">
        <option>General Inquiry</option><option>Investor Inquiry</option><option>Property Acquisition Opportunity</option><option>Tenant / Leasing Inquiry</option><option>Partnership Discussion</option><option>Professional Services</option>
      </select></div>
      {form_fields("General Inquiry").replace('<input type="hidden" name="inquiryType" value="General Inquiry">', "")}
    </form>
    <p class="mt-4 text-sm"><a href="contact.html" class="text-gold-600 font-semibold">Open the full contact hub →</a></p>
  </div>
</section>
"""
    html += footer(p)
    html += scripts_end(p, ["compare-slider.js", "portfolio.js", "map.js"])
    write("index.html", html)


def gen_portfolio() -> None:
    p = ""
    html = head(
        "Portfolio Explorer | Idlewood Capital",
        "Explore Idlewood Capital's Carolinas retail portfolio with filters, search, and an interactive map.",
        "/portfolio.html",
        p,
        extra=LEAFLET,
    )
    html += nav(p, "portfolio")
    html += page_hero(
        "Portfolio",
        "Carolinas Retail Portfolio",
        "Filter by status, strategy, and market — or explore the interactive map.",
    )
    html += f"""
    <section class="py-16 bg-white" data-portfolio-explorer data-asset-prefix="">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap gap-2 mb-4">
                <span class="text-xs font-semibold uppercase tracking-wider text-gray-500 self-center mr-2">Status</span>
                <button type="button" data-filter-status="all" class="px-3 py-1.5 text-sm font-semibold border border-gray-900 bg-gray-900 text-white">All</button>
                <button type="button" data-filter-status="active" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Active / Stabilized</button>
                <button type="button" data-filter-status="reno" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Under Renovation / Lease-Up</button>
                <button type="button" data-filter-status="completed" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Completed</button>
            </div>
            <div class="flex flex-wrap gap-2 mb-4">
                <span class="text-xs font-semibold uppercase tracking-wider text-gray-500 self-center mr-2">Strategy</span>
                <button type="button" data-filter-strategy="all" class="px-3 py-1.5 text-sm font-semibold border border-gray-900 bg-gray-900 text-white">All</button>
                <button type="button" data-filter-strategy="Value-Add" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Value-Add</button>
                <button type="button" data-filter-strategy="Redevelopment" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Redevelopment</button>
            </div>
            <div class="flex flex-wrap gap-2 mb-6">
                <span class="text-xs font-semibold uppercase tracking-wider text-gray-500 self-center mr-2">Market</span>
                <button type="button" data-filter-market="all" class="px-3 py-1.5 text-sm font-semibold border border-gray-900 bg-gray-900 text-white">All</button>
                <button type="button" data-filter-market="Charlotte" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Charlotte</button>
                <button type="button" data-filter-market="Concord" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Concord</button>
                <button type="button" data-filter-market="Mint Hill" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Mint Hill</button>
                <button type="button" data-filter-market="Columbia, SC" class="px-3 py-1.5 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Columbia, SC</button>
            </div>
            <div class="flex flex-wrap items-center gap-4 mb-8">
                <input data-portfolio-search type="search" placeholder="Search by name, market, or submarket" class="flex-1 min-w-[220px] border border-gray-300 px-3 py-2 text-sm" aria-label="Search portfolio">
                <div class="flex gap-2">
                    <button type="button" data-view="grid" class="px-3 py-2 text-sm font-semibold bg-gray-900 text-white">Grid</button>
                    <button type="button" data-view="table" class="px-3 py-2 text-sm font-semibold bg-white text-gray-700 border border-gray-200">Table</button>
                </div>
                <p class="text-sm text-gray-500"><span data-portfolio-count>11</span> properties</p>
                <a href="leasing.html" class="text-sm text-gold-600 font-semibold ml-auto">Retail leasing →</a>
            </div>
            <div class="mb-10">
                <div data-leaflet-map data-asset-prefix="" class="leaflet-map border border-gray-200" role="region" aria-label="Interactive Carolinas portfolio map"></div>
            </div>
            <div data-portfolio-grid class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5"></div>
            <div data-portfolio-table class="hidden overflow-x-auto mt-6">
                <table class="min-w-full text-left">
                    <thead class="text-xs uppercase tracking-wider text-gray-500 border-b"><tr>
                        <th class="py-3 pr-4">Property</th><th class="py-3 pr-4">Market</th><th class="py-3 pr-4">Strategy</th><th class="py-3 pr-4">Size</th><th class="py-3">Status</th>
                    </tr></thead>
                    <tbody data-portfolio-table-body></tbody>
                </table>
            </div>
            <p data-portfolio-empty class="hidden text-gray-500 text-sm mt-6">No properties match these filters.</p>
            <p class="text-xs text-gray-500 max-w-3xl mt-10">{KORNEGAY_ATTR}</p>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p, ["portfolio.js", "map.js"])
    write("portfolio.html", html)


def gen_strategy() -> None:
    p = ""
    html = head(
        "Investment Strategy | Idlewood Capital",
        "Idlewood Capital's value-add and redevelopment playbook for Carolinas neighborhood retail.",
        "/strategy.html",
        p,
    )
    html += nav(p, "strategy")
    html += page_hero(
        "Strategy",
        "Investment Strategy &amp; Value-Add Playbook",
        "Relationship-driven retail investing in the Carolinas — one asset class, two strategies, and a four-stage value-creation lifecycle.",
    )
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-2 gap-12">
            <div>
                <h2 class="font-display text-3xl font-bold text-gray-900">Single Asset-Class Thesis</h2>
                <p class="mt-4 text-gray-700 leading-relaxed">We buy multi-tenant neighborhood, community, and strip retail. Relationships are the #1 key to our business — leveraged with brokers, sellers, lenders, tenants, vendors, partners, and investors.</p>
            </div>
            <div class="bg-gray-50 border border-gray-100 p-8">
                <h3 class="font-display text-xl font-semibold mb-4">Target Deal Profile</h3>
                <ul class="space-y-3 text-sm text-gray-700">
                    <li><strong>Type:</strong> Multi-tenant neighborhood, community, and strip retail</li>
                    <li><strong>Size:</strong> 10,000+ SF</li>
                    <li><strong>Price:</strong> Up to $30,000,000</li>
                    <li><strong>Strategies:</strong> Value-Add, Redevelopment, and Core-Plus</li>
                    <li><strong>Geography:</strong> NC, SC, VA, GA, and TN, plus broader Sunbelt FL and TX</li>
                </ul>
                <a href="acquisitions.html" class="inline-block mt-6 text-gold-600 font-semibold">Full acquisitions criteria →</a>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-900 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <p class="text-gold-500 text-sm font-semibold tracking-wider uppercase mb-3">Why Carolinas Retail</p>
            <h2 class="font-display text-3xl md:text-4xl font-bold mb-4">Market Tailwinds · Q3 2026</h2>
            <p class="text-gray-300 max-w-3xl mb-10">Verified public market context supporting Idlewood's focus on neighborhood, community, and strip retail in the Carolinas and Southeast.</p>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                <div class="border border-white/10 p-5"><p class="text-2xl font-display font-bold text-gold-500">3.3%</p><p class="mt-2 text-sm text-gray-300">Charlotte MSA vacancy</p><p class="mt-2 text-xs text-gray-500">$27.18/SF asking · 6.87% avg cap · Matthews Q3 2026</p></div>
                <div class="border border-white/10 p-5"><p class="text-2xl font-display font-bold text-gold-500">6.92%</p><p class="mt-2 text-sm text-gray-300">Southeast avg cap rate</p><p class="mt-2 text-xs text-gray-500">60% private buyers · Northmarq Q3 2026</p></div>
                <div class="border border-white/10 p-5"><p class="text-2xl font-display font-bold text-gold-500">9.6M SF</p><p class="mt-2 text-sm text-gray-300">U.S. net absorption</p><p class="mt-2 text-xs text-gray-500">4.8% availability · CBRE Q3 2026</p></div>
                <div class="border border-white/10 p-5"><p class="text-2xl font-display font-bold text-gold-500">~$253M</p><p class="mt-2 text-sm text-gray-300">Harris Teeter Charlotte modernization</p><p class="mt-2 text-xs text-gray-500">CBJ Dec 7, 2026</p></div>
            </div>
            <p class="mt-8 text-xs text-gray-500 max-w-4xl">Sources: <a class="text-gold-500" href="https://www.matthews.com/insights/charlotte-retail-market-report-q3-2026" rel="noopener noreferrer" target="_blank">Matthews Q3 2026</a>; <a class="text-gold-500" href="https://www.northmarq.com/insights/research/q3-2026-marketsnapshot-multi-tenant-retail" rel="noopener noreferrer" target="_blank">Northmarq Q3 2026</a>; <a class="text-gold-500" href="https://www.cbre.com/insights/figures/q3-2026-us-retail-market-report" rel="noopener noreferrer" target="_blank">CBRE Q3 2026</a>; <a class="text-gold-500" href="https://www.bizjournals.com/charlotte/news/2026/12/07/harris-teeter-grocery-fuel-expansion-new-store.html" rel="noopener noreferrer" target="_blank">Charlotte Business Journal Dec 7, 2026</a>. Third-party market context only — not Idlewood asset metrics.</p>
        </div>
    </section>

    <section class="py-16 section-cream" data-accordion>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-8">How We Create Value</h2>
            <div class="space-y-3 max-w-4xl">
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="true" aria-controls="stage-1"><span class="font-display text-lg font-semibold">1. Acquire at a Disciplined Basis</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="stage-1" class="accordion-panel px-6 pb-5 text-gray-700 text-sm">Source and underwrite multi-tenant retail with stable in-place cash flow and a clear path to operational and leasing upside — always at a disciplined basis.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-2"><span class="font-display text-lg font-semibold">2. Reposition &amp; Upgrade</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="stage-2" class="accordion-panel px-6 pb-5 text-gray-700 text-sm" hidden>Facade, systems, demising, and site improvements that elevate the center for tenants and neighborhood customers.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-3"><span class="font-display text-lg font-semibold">3. Curate &amp; Lease</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="stage-3" class="accordion-panel px-6 pb-5 text-gray-700 text-sm" hidden>Thoughtful tenant mix and mark-to-market leasing that strengthen the center's role in its neighborhood.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-4"><span class="font-display text-lg font-semibold">4. Stabilize &amp; Hold</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="stage-4" class="accordion-panel px-6 pb-5 text-gray-700 text-sm" hidden>Hands-on asset management with a long-term ownership mindset across the Carolinas portfolio.</div>
                </div>
            </div>
        </div>
    </section>

    <section class="py-16 bg-white" data-compare-showcase>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-4">Flagship Case Studies</h2>
            <p class="text-gray-600 mb-8 max-w-3xl">Problem → Execution → Result across Idlewood's Carolinas portfolio.</p>
            <div class="flex flex-wrap gap-2 mb-6">
                <button type="button" data-compare-tab="gervais" class="px-4 py-2 text-sm font-semibold border bg-gray-900 text-white">2710 Gervais</button>
                <button type="button" data-compare-tab="lawyers" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">Lawyer's Square</button>
                <button type="button" data-compare-tab="union" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">South Union</button>
            </div>
            <div data-compare-panel="gervais" class="hidden">
                {slider("assets/images/portfolio/2710-gervais/before.jpg","assets/images/portfolio/2710-gervais/after.jpg","Before","After","Before","After")}
                {per_block("Corridor retail needed a Class A reset.","Full 2025–2026 base-building renovation and re-leasing.","100% leased neighborhood retail in Columbia, SC.")}
            </div>
            <div data-compare-panel="lawyers" class="hidden">
                <img src="assets/images/portfolio/lawyers-square.jpg" alt="Lawyer's Square" class="w-full max-h-[420px] object-cover rounded-xl">
                {per_block("Anchored Mint Hill center opportunity.","Acquired February 2026 with 14 tenants.","Active · 100% occupied.")}
            </div>
            <div data-compare-panel="union" class="hidden">
                {slider("assets/images/portfolio/south-union-shopping-center/south-union-today-aerial.jpg","assets/images/news/south-union-1.jpg","Today","Vision","Today","Vision")}
                <p class="mt-3 text-sm text-gray-500 text-center">Conceptual rendering.</p>
                {per_block("Food Lion-anchored center needed facade repositioning.","JV with Morgan Company; construction expected Q1 2027.","Active redevelopment with anchor open through construction.")}
            </div>
            <p class="mt-6 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p, ["compare-slider.js"])
    write("strategy.html", html)


def gen_acquisitions() -> None:
    p = ""
    pdf = "assets/docs/idlewood-capital-acquisition-criteria.pdf"
    html = head(
        "Acquisitions | Idlewood Capital",
        "Idlewood Capital buy box for brokers and sellers — multi-tenant neighborhood retail across the Southeast and Sunbelt.",
        "/acquisitions.html",
        p,
    )
    html += nav(p, "acquisitions")
    html += page_hero(
        "Acquisitions",
        "For Brokers &amp; Sellers",
        "We buy multi-tenant neighborhood, community, and strip retail — reviewed directly by principals.",
    )
    html += f"""
    <section class="py-8 bg-white border-b border-gray-100">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-wrap gap-4">
            <a href="{pdf}" download class="inline-flex items-center px-6 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold shadow-sm hover:from-gold-600 hover:to-gold-700">Download 1-Page Broker Buy Box (PDF)</a>
            <a href="#deal-fit" class="inline-flex items-center px-6 py-3 border border-gray-300 font-semibold text-gray-800">Does Your Deal Fit?</a>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-12">
                <div>
                    <div class="flex flex-wrap items-center justify-between gap-3 mb-6">
                        <h2 class="font-display text-3xl font-bold text-gray-900">Buy Box</h2>
                        <a href="{pdf}" download class="text-sm font-semibold text-gold-600 hover:text-gold-700">Download PDF →</a>
                    </div>
                    <dl class="space-y-4 text-sm">
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 border-b border-gray-100 pb-4"><dt class="font-semibold text-gold-700">Property Type</dt><dd class="sm:col-span-2 text-gray-700">Multi-tenant neighborhood, community, and strip retail centers</dd></div>
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 border-b border-gray-100 pb-4"><dt class="font-semibold text-gold-700">Size</dt><dd class="sm:col-span-2 text-gray-700">10,000+ SF</dd></div>
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 border-b border-gray-100 pb-4"><dt class="font-semibold text-gold-700">Price</dt><dd class="sm:col-span-2 text-gray-700">Up to $30,000,000</dd></div>
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 border-b border-gray-100 pb-4"><dt class="font-semibold text-gold-700">Strategy</dt><dd class="sm:col-span-2 text-gray-700">Value-Add, Redevelopment, and Core-Plus</dd></div>
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 border-b border-gray-100 pb-4"><dt class="font-semibold text-gold-700">Geography</dt><dd class="sm:col-span-2 text-gray-700">Core Southeast: NC, SC, VA, GA, and TN. Broader Sunbelt: FL and TX.</dd></div>
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-2"><dt class="font-semibold text-gold-700">Exclusions</dt><dd class="sm:col-span-2 text-gray-700">Malls, typical single-tenant net lease, standalone office, industrial, and multifamily</dd></div>
                    </dl>
                </div>
                <div>{southeast_map_svg()}</div>
            </div>
        </div>
    </section>

    <section id="deal-fit" class="py-16 bg-gray-50">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-3">Does Your Deal Fit?</h2>
            <p class="text-gray-600 mb-8">Quick-check for brokers and sellers. Every opportunity still receives a personal principal review.</p>
            <form data-deal-fit data-deal-fit-form="#deal-submission-form" class="bg-white border border-gray-200 p-6 sm:p-8 grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div><label class="block text-sm font-medium mb-1">Property type</label>
                    <select name="fitType" required class="w-full border border-gray-300 px-3 py-2">
                        <option value="neighborhood">Neighborhood retail</option>
                        <option value="community">Community retail</option>
                        <option value="strip">Strip retail</option>
                        <option value="mall">Mall</option>
                        <option value="stnl">Typical STNL</option>
                        <option value="office">Standalone office</option>
                        <option value="industrial">Industrial</option>
                        <option value="multifamily">Multifamily</option>
                    </select></div>
                <div><label class="block text-sm font-medium mb-1">Size (SF)</label><input name="fitSf" type="number" min="0" required class="w-full border border-gray-300 px-3 py-2"></div>
                <div><label class="block text-sm font-medium mb-1">State</label>
                    <select name="fitState" required class="w-full border border-gray-300 px-3 py-2">
                        <option value="NC">North Carolina</option><option value="SC">South Carolina</option><option value="VA">Virginia</option><option value="GA">Georgia</option><option value="TN">Tennessee</option><option value="FL">Florida</option><option value="TX">Texas</option><option value="OTHER">Other</option>
                    </select></div>
                <div><label class="block text-sm font-medium mb-1">Indicative price (optional)</label><input name="fitPrice" type="text" class="w-full border border-gray-300 px-3 py-2"></div>
                <div class="sm:col-span-2"><button type="submit" class="px-6 py-3 bg-gray-900 text-white font-semibold">Check Fit</button></div>
                <div class="sm:col-span-2" data-deal-fit-result hidden></div>
            </form>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-center mb-10">How We Work With Brokers &amp; Sellers</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
                <div><p class="text-gold-600 font-display text-4xl font-bold">1</p><h3 class="mt-3 font-semibold">Share the Opportunity</h3><p class="mt-2 text-sm text-gray-600">Send a brief package or use the form below.</p></div>
                <div><p class="text-gold-600 font-display text-4xl font-bold">2</p><h3 class="mt-3 font-semibold">Principal Review</h3><p class="mt-2 text-sm text-gray-600">Direct review by Idlewood principals — no investment-committee layers.</p></div>
                <div><p class="text-gold-600 font-display text-4xl font-bold">3</p><h3 class="mt-3 font-semibold">Clear Next Steps</h3><p class="mt-2 text-sm text-gray-600">Interest, clarifying questions, or a polite pass.</p></div>
            </div>
        </div>
    </section>

    <section class="py-12 bg-gray-900 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-wrap items-center justify-between gap-6">
            <div><h2 class="font-display text-2xl font-bold">Off-Market Seller Callout</h2><p class="mt-2 text-gray-300 max-w-2xl">Selling a neighborhood retail center quietly? We welcome confidential conversations with owners and their advisors.</p></div>
            <a href="#deal-submission-form" class="px-6 py-3 bg-gradient-to-r from-gold-500 to-gold-600 font-semibold">Start a Conversation</a>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold mb-6">Deal Submission</h2>
            <form id="deal-submission-form" data-contact-form class="bg-white border border-gray-200 p-6 sm:p-8" action="/api/contact" method="post">
                {form_fields("Property Acquisition Opportunity", extra_html='''
                <div class="mt-4 grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div><label class="block text-sm font-medium mb-1">Company</label><input data-pack="Company" class="w-full border border-gray-300 px-3 py-2" type="text"></div>
                    <div><label class="block text-sm font-medium mb-1">Property address</label><input data-pack="Property address" class="w-full border border-gray-300 px-3 py-2" type="text"></div>
                    <div><label class="block text-sm font-medium mb-1">Size (SF)</label><input data-pack="Size (SF)" class="w-full border border-gray-300 px-3 py-2" type="text"></div>
                    <div><label class="block text-sm font-medium mb-1">Asking price (optional)</label><input data-pack="Asking price" class="w-full border border-gray-300 px-3 py-2" type="text"></div>
                </div>''')}
            </form>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p, ["deal-fit.js"])
    write("acquisitions.html", html)


def gen_leasing() -> None:
    p = ""
    html = head(
        "Retail Leasing | Idlewood Capital",
        "Inquire about retail leasing at Idlewood Capital centers in Charlotte and Concord.",
        "/leasing.html",
        p,
    )
    html += nav(p, "home")
    html += page_hero(
        "Leasing",
        "Retail Leasing / For Tenants",
        "Neighborhood locations and renovated storefronts across the Carolinas portfolio.",
    )
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-3">Active Leasing</h2>
            <p class="text-gray-600 max-w-3xl mb-8">Select spaces available — inquire for current availability and leasing flyer.</p>
            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Charlotte · NoDa</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/2025-north-davidson.html">2025 N Davidson</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Adaptive-reuse retail in NoDa targeting 1Q 2027 delivery. Select spaces available — inquire for current availability and leasing flyer.</p>
                </article>
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Charlotte · Derita</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/derita-plaza.html">Derita Plaza</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Neighborhood strip along W Sugar Creek Road. Select spaces available — inquire for current availability and leasing flyer.</p>
                </article>
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Concord</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/south-union-shopping-center.html">South Union Shopping Center</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Food Lion-anchored center with active lease-up. Select spaces available — inquire for current availability and leasing flyer.</p>
                </article>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold mb-6">Fully Leased — Join Waitlist</h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                <a href="portfolio/lawyers-square.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold">Lawyer's Square</p><p class="text-xs text-gray-500 mt-1">Mint Hill · Fully Leased</p></a>
                <a href="portfolio/8910-south-tryon.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold">8910 South Tryon</p><p class="text-xs text-gray-500 mt-1">Steele Creek · Fully Leased</p></a>
                <a href="portfolio/2710-gervais.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold">2710 Gervais Street</p><p class="text-xs text-gray-500 mt-1">Columbia, SC · Fully Leased</p></a>
                <a href="portfolio/monroe-road.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold">Monroe Road</p><p class="text-xs text-gray-500 mt-1">Oakhurst · Fully Leased</p></a>
                <a href="portfolio/city-green.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold">City Green</p><p class="text-xs text-gray-500 mt-1">Uptown · Fully Leased</p></a>
            </div>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-2 gap-12">
            <div>
                <h2 class="font-display text-3xl font-bold mb-4">Tenant Mix Highlights</h2>
                <p class="text-gray-700 leading-relaxed">Centers in the portfolio include national and local retail, food, and service concepts — for example Food Lion at South Union, and Salons by JC and Melrose Market at 2710 Gervais. Tenant names are listed as occupants of the properties.</p>
                <h3 class="mt-10 font-display text-2xl font-semibold">Landlord Approach</h3>
                <p class="mt-3 text-gray-700 leading-relaxed">Hands-on ownership, clear communication, and spaces designed for operators who want to be part of the community fabric.</p>
            </div>
            <div class="border border-gray-200 p-6 sm:p-8">
                <h3 class="font-display text-2xl font-semibold mb-6">Leasing Inquiry</h3>
                <form data-contact-form action="/api/contact" method="post">
                    {form_fields("Tenant / Leasing Inquiry", extra_html='''
                <div class="mt-4">
                    <label class="block text-sm font-medium mb-1">Property of interest</label>
                    <select data-pack="Property of interest" class="w-full border border-gray-300 px-3 py-2">
                        <option>2025 N Davidson</option>
                        <option>Derita Plaza</option>
                        <option>South Union Shopping Center</option>
                        <option>Waitlist — Lawyer's Square</option>
                        <option>Waitlist — 8910 South Tryon</option>
                        <option>Waitlist — 2710 Gervais</option>
                        <option>Waitlist — Monroe Road</option>
                        <option>Waitlist — City Green</option>
                        <option>General leasing inquiry</option>
                    </select>
                </div>
                <div class="mt-4">
                    <label class="block text-sm font-medium mb-1">Notes on space needs</label>
                    <input data-pack="Space needs" class="w-full border border-gray-300 px-3 py-2" type="text" placeholder="Optional">
                </div>''')}
                </form>
            </div>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("leasing.html", html)


def gen_investors() -> None:
    p = ""
    important = """
            <aside class="mt-16 border border-gray-200 bg-gray-50 p-6 sm:p-8 text-sm text-gray-700 leading-relaxed space-y-4">
                <h2 class="font-display text-xl font-semibold text-gray-900">Important Information</h2>
                <p>This page provides general background on Idlewood Capital's investment approach and is for informational purposes only. Nothing on this website is an offer to sell, or a solicitation of an offer to buy, any security or any interest in any property, or a recommendation of any investment strategy. Idlewood Capital does not offer securities to the public through this website. Any future investment opportunity, if offered, would be made only to qualified investors in a private transaction pursuant to definitive offering documents, which would control over any information here.</p>
                <h3 class="font-semibold text-gray-900 pt-2">Risks &amp; Forward-Looking Statements</h3>
                <p>Real estate investments are illiquid and involve risk, including the possible loss of some or all principal. Statements about plans, strategy, or markets are forward-looking and reflect current views; actual results may differ materially, and Idlewood Capital has no obligation to update them. Information on current or past properties is illustrative only, and past performance does not guarantee future results.</p>
            </aside>
"""
    html = head(
        "For Equity Investors | Idlewood Capital",
        "Partner with Idlewood Capital — background on our Carolinas retail platform for private investors and institutional JV partners.",
        "/investors.html",
        p,
    )
    html += nav(p, "investors")
    html += """
    <section class="page-hero pt-32 pb-16 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8" data-reveal>
            <p class="text-gold-500 text-sm font-semibold tracking-wider uppercase mb-3">Investors</p>
            <h1 class="font-display text-3xl sm:text-4xl md:text-5xl font-bold max-w-4xl">Partner With Us</h1>
            <p class="mt-5 text-lg text-gray-300 max-w-3xl">Relationship-driven retail investing in the Carolinas — for private and high-net-worth investors, and for family offices and institutional JV partners.</p>
            <a href="#connect" class="inline-flex mt-8 px-7 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold">Request Platform Overview</a>
        </div>
    </section>
"""
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
                <div class="border-t-4 border-gold-500 p-8 bg-gray-50">
                    <h2 class="font-display text-2xl font-semibold">Private &amp; High-Net-Worth Investors</h2>
                    <p class="mt-4 text-gray-700 leading-relaxed">Individuals and families seeking a relationship-first sponsor focused on neighborhood retail in high-growth Southeastern markets.</p>
                </div>
                <div class="border-t-4 border-gray-900 p-8 bg-gray-50">
                    <h2 class="font-display text-2xl font-semibold">Family Offices &amp; Institutional JV Partners</h2>
                    <p class="mt-4 text-gray-700 leading-relaxed">Partners looking for a local Carolinas operator with principal access, clear communication, and a single-asset-class focus.</p>
                    <a href="#connect" class="inline-flex mt-6 px-5 py-2.5 bg-gray-900 text-white text-sm font-semibold">Request Platform Overview</a>
                </div>
            </div>
        </div>
    </section>

    <section class="py-16 section-cream">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-3 gap-8">
            <div><h3 class="font-display text-xl font-semibold">Governance</h3><p class="mt-3 text-sm text-gray-700">Direct principal involvement from the founder and managing principal.</p></div>
            <div><h3 class="font-display text-xl font-semibold">Alignment</h3><p class="mt-3 text-sm text-gray-700">Relationships at every level with a long-term ownership mindset.</p></div>
            <div><h3 class="font-display text-xl font-semibold">Reporting Discipline</h3><p class="mt-3 text-sm text-gray-700">Existing partners receive structured updates. Prospective partners can request information on our reporting cadence below.</p></div>
        </div>
    </section>

    <section class="py-16 bg-white" data-accordion>
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold mb-8">Prospective Partner FAQ</h2>
            <div class="space-y-3">
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="true" aria-controls="faq1"><span class="font-semibold">What does Idlewood invest in?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq1" class="accordion-panel px-5 pb-4 text-sm text-gray-700">Multi-tenant neighborhood, community, and strip retail — primarily across the Carolinas.</div>
                </div>
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="false" aria-controls="faq2"><span class="font-semibold">How do I request firm materials?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq2" class="accordion-panel px-5 pb-4 text-sm text-gray-700" hidden>Use the form below to request a Platform Overview. Our team reviews inquiries personally.</div>
                </div>
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="false" aria-controls="faq3"><span class="font-semibold">How do current investors reach the team?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq3" class="accordion-panel px-5 pb-4 text-sm text-gray-700" hidden>Existing investors can use the <a class="text-gold-600" href="investor-portal.html">Investor Portal</a> inquiry page or email info@idlewoodcapital.com.</div>
                </div>
            </div>
        </div>
    </section>

    <section id="connect" class="py-16 bg-gray-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold mb-4">Firm Materials</h2>
            <p class="text-gray-600 max-w-3xl mb-8">Platform overview materials are available by request. Submitting the form does not create an investor relationship.</p>
            <div class="max-w-2xl bg-white border border-gray-200 p-6 sm:p-8">
                <h3 class="font-display text-2xl font-semibold mb-6">Connect With Our Team</h3>
                <form data-contact-form action="/api/contact" method="post">
                    {form_fields("Investor Inquiry", extra_html='''
                <div class="mt-4">
                    <label class="block text-sm font-medium mb-1">Investor type</label>
                    <select data-pack="Investor type" class="w-full border border-gray-300 px-3 py-2">
                        <option value="">Select…</option>
                        <option>Private / High-Net-Worth</option>
                        <option>Family Office</option>
                        <option>Institutional JV Partner</option>
                        <option>Other</option>
                    </select>
                </div>
                <div class="mt-4">
                    <label class="block text-sm font-medium mb-1">Materials requested</label>
                    <select id="materials-requested" data-pack="Materials requested" class="w-full border border-gray-300 px-3 py-2">
                        <option>Platform Overview Request</option>
                        <option>Broker Buy Box</option>
                        <option>General introduction</option>
                    </select>
                </div>''')}
                </form>
            </div>
            {important}
        </div>
    </section>
    <script>
    document.addEventListener('DOMContentLoaded', function () {{
      if (location.hash === '#connect') {{
        var sel = document.getElementById('materials-requested');
        if (sel) sel.value = 'Platform Overview Request';
      }}
      document.querySelectorAll('a[href="#connect"]').forEach(function (a) {{
        a.addEventListener('click', function () {{
          var sel = document.getElementById('materials-requested');
          if (sel) sel.value = 'Platform Overview Request';
        }});
      }});
    }});
    </script>
"""
    html += footer(p)
    html += scripts_end(p)
    write("investors.html", html)


def patch_about_news_link() -> None:
    path = Path(__file__).resolve().parents[1] / "about.html"
    t = path.read_text(encoding="utf-8")
    if "news.html" not in t.split("Firm Story", 1)[-1][:800]:
        t = t.replace(
            "Idlewood Capital was formed in January 2025 to focus full time on building a retail investment platform across the Carolinas and Southeast.</p>",
            "Idlewood Capital was formed in January 2025 to focus full time on building a retail investment platform across the Carolinas and Southeast.</p>\n            <p class=\"mt-4\"><a class=\"text-gold-600 font-semibold\" href=\"news.html\">Read recent milestones →</a></p>",
            1,
        )
        path.write_text(t, encoding="utf-8")
        print("about news link added")


def write_sitemap() -> None:
    pages = [
        "",
        "portfolio.html",
        "strategy.html",
        "investors.html",
        "investor-portal.html",
        "acquisitions.html",
        "leasing.html",
        "news.html",
        "news/south-union-acquisition.html",
        "news/noda-north-davidson-retail.html",
        "news/2710-gervais-redevelopment-complete.html",
        "news/2026-carolinas-retail-expansion.html",
        "about.html",
        "contact.html",
        "legal/privacy-policy.html",
        "legal/terms-of-use.html",
        "portfolio/2025-north-davidson.html",
        "portfolio/south-union-shopping-center.html",
        "portfolio/lawyers-square.html",
        "portfolio/8910-south-tryon.html",
        "portfolio/derita-plaza.html",
        "portfolio/2710-gervais.html",
        "portfolio/noda-tryon-land.html",
        "portfolio/monroe-road.html",
        "portfolio/city-green.html",
        "portfolio/central-ave.html",
        "portfolio/2422-sugar-creek.html",
        "assets/docs/idlewood-capital-acquisition-criteria.pdf",
    ]
    urls = []
    for pg in pages:
        loc = "https://www.idlewoodcapital.com/" + pg if pg else "https://www.idlewoodcapital.com/"
        urls.append(f"  <url><loc>{loc}</loc></url>")
    write(
        "sitemap.xml",
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n",
    )
    write(
        "robots.txt",
        """User-agent: *
Allow: /

Disallow: /backup/

Sitemap: https://www.idlewoodcapital.com/sitemap.xml
""",
    )


if __name__ == "__main__":
    gen_index()
    gen_portfolio()
    gen_strategy()
    gen_acquisitions()
    gen_leasing()
    gen_investors()
    patch_about_news_link()
    write_sitemap()
    print("refine pages done")
