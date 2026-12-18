#!/usr/bin/env python3
"""Generate index.html, portfolio.html, strategy.html"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_expansion import (
    head, nav, footer, scripts_end, page_hero, form_fields,
    carolinas_map_svg, KORNEGAY_ATTR, write, FORM_DISCLAIMER,
)


def compare_panel(pid, title, before, after, bl, al, balt, aalt, note=""):
    note_html = f'<p class="mt-3 text-sm text-gray-500 text-center">{note}</p>' if note else ""
    return f"""
            <div data-compare-panel="{pid}" class="hidden">
                <p class="text-sm font-semibold text-gray-700 mb-3">{title}</p>
                <div class="compare-slider aspect-[16/9] max-h-[520px]" aria-label="{title}">
                    <img src="{after}" alt="{aalt}" width="1600" height="900">
                    <div class="compare-after">
                        <img src="{before}" alt="{balt}" width="1600" height="900">
                    </div>
                    <div class="compare-handle" aria-hidden="true"></div>
                    <span class="compare-label compare-label--before">{bl}</span>
                    <span class="compare-label compare-label--after">{al}</span>
                </div>
                {note_html}
            </div>"""


def gen_index():
    prefix = ""
    html = head(
        "Idlewood Capital | Relationship-Driven Retail Investing in the Carolinas",
        "Idlewood Capital owns and manages neighborhood, community, and strip retail across the Carolinas and Southeast.",
        "/",
        prefix,
    )
    html += nav(prefix, "home")
    html += f"""
    <section class="page-hero min-h-[88vh] flex items-center pt-24 pb-16">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 w-full">
            <div class="max-w-4xl" data-reveal>
                <img src="assets/images/logo.svg" alt="Idlewood Capital" class="h-16 w-auto mb-8 brightness-0 invert opacity-90">
                <p class="text-gold-500 text-sm font-semibold tracking-[0.2em] uppercase mb-4">Idlewood Capital</p>
                <h1 class="font-display text-4xl sm:text-5xl md:text-6xl font-bold text-white leading-tight">
                    Relationship-driven retail investing in the Carolinas.
                </h1>
                <p class="mt-6 text-lg sm:text-xl text-gray-300 max-w-2xl leading-relaxed">
                    We own and manage neighborhood, community, and strip retail across the Carolinas and Southeast.
                </p>
                <div class="mt-10 flex flex-wrap gap-4">
                    <a href="portfolio.html" class="inline-flex px-7 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold hover:from-gold-600 hover:to-gold-700 transition-all">View Portfolio</a>
                    <a href="investors.html" class="inline-flex px-7 py-3 border border-white/30 text-white font-semibold hover:border-gold-500 hover:text-gold-500 transition-all">Partner With Us</a>
                </div>
            </div>
        </div>
    </section>

    <section class="section-cream py-16 border-b border-gray-200">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6" data-reveal>
                <a href="investors.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500 transition-colors">
                    <p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Equity</p>
                    <h2 class="font-display text-xl font-semibold text-gray-900 group-hover:text-gold-600">For Equity Investors</h2>
                    <p class="mt-3 text-sm text-gray-600">Connect with our team about Idlewood's Carolinas retail platform.</p>
                </a>
                <a href="acquisitions.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500 transition-colors">
                    <p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Acquisitions</p>
                    <h2 class="font-display text-xl font-semibold text-gray-900 group-hover:text-gold-600">For Brokers &amp; Sellers</h2>
                    <p class="mt-3 text-sm text-gray-600">Review our buy box and submit neighborhood retail opportunities.</p>
                </a>
                <a href="leasing.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500 transition-colors">
                    <p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Leasing</p>
                    <h2 class="font-display text-xl font-semibold text-gray-900 group-hover:text-gold-600">For Retail Tenants</h2>
                    <p class="mt-3 text-sm text-gray-600">Explore market-ready suites in Charlotte, Concord, and beyond.</p>
                </a>
                <a href="portfolio.html" class="group block p-6 bg-white border border-gray-100 hover:border-gold-500 transition-colors">
                    <p class="text-xs font-semibold tracking-wider uppercase text-gold-600 mb-2">Portfolio</p>
                    <h2 class="font-display text-xl font-semibold text-gray-900 group-hover:text-gold-600">Explore Portfolio</h2>
                    <p class="mt-3 text-sm text-gray-600">Filter active assets, renovations, and completed work across the Carolinas.</p>
                </a>
            </div>
        </div>
    </section>

    <section class="py-14 bg-gray-900 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-2 lg:grid-cols-4 gap-8 text-center" data-reveal>
                <div>
                    <p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">10</p>
                    <p class="mt-2 text-sm text-gray-300">Active Properties</p>
                </div>
                <div>
                    <p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">220,000+</p>
                    <p class="mt-2 text-sm text-gray-300">SF Owned Retail</p>
                </div>
                <div>
                    <p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">2</p>
                    <p class="mt-2 text-sm text-gray-300">Carolinas Metros</p>
                </div>
                <div>
                    <p class="font-display text-3xl sm:text-4xl font-bold text-gold-500">2016</p>
                    <p class="mt-2 text-sm text-gray-300">Investing Since</p>
                </div>
            </div>
            <p class="mt-8 text-xs text-gray-500 text-center max-w-3xl mx-auto">Portfolio Snapshot as of Q4 2026 platform materials. Active owned properties include nine retail building assets and one Plaza Midwood redevelopment site. Square footage shown as 220,000+ SF owned retail GLA.</p>
        </div>
    </section>

    <section class="section-soft py-20">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="max-w-3xl mb-12" data-reveal>
                <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Two Strategies</p>
                <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Value-Add and Redevelopment</h2>
                <p class="mt-4 text-lg text-gray-600">One asset class — multi-tenant neighborhood, community, and strip retail — executed through two complementary approaches.</p>
            </div>
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-8" data-reveal>
                <div class="border-t-4 border-gold-500 bg-white p-8 shadow-sm">
                    <h3 class="font-display text-2xl font-semibold text-gray-900">Value-Add</h3>
                    <p class="mt-4 text-gray-700 leading-relaxed">Buy at a disciplined basis with stable in-place cash flow, then pursue mark-to-market leasing and operational upside through thoughtful repositioning.</p>
                    <p class="mt-4 text-sm text-gray-500">Proof points: <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/monroe-road.html">Monroe Road</a>, <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/lawyers-square.html">Lawyer's Square</a>, and <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/8910-south-tryon.html">8910 South Tryon</a>.</p>
                </div>
                <div class="border-t-4 border-gray-900 bg-white p-8 shadow-sm">
                    <h3 class="font-display text-2xl font-semibold text-gray-900">Redevelopment / Adaptive Reuse</h3>
                    <p class="mt-4 text-gray-700 leading-relaxed">Redevelop and reposition existing properties — including adaptive reuse that converts buildings to retail — for stronger neighborhood centers.</p>
                    <p class="mt-4 text-sm text-gray-500">Proof points: <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/south-union-shopping-center.html">South Union</a>, <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/2025-north-davidson.html">2025 North Davidson</a>, and <a class="text-gold-600 hover:text-gold-700 font-medium" href="portfolio/2710-gervais.html">2710 Gervais</a>.</p>
                </div>
            </div>
            <p class="mt-8"><a href="strategy.html" class="text-gold-600 hover:text-gold-700 font-semibold">Read the investment playbook →</a></p>
        </div>
    </section>

    <section class="py-20 bg-gray-50" data-compare-showcase>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="max-w-3xl mb-10" data-reveal>
                <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Transformations</p>
                <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Before / After Showcase</h2>
                <p class="mt-4 text-lg text-gray-600">Drag the slider to compare renovations and conceptual visions across the portfolio.</p>
            </div>
            <div class="flex flex-wrap gap-2 mb-8" role="tablist" aria-label="Transformation properties">
                <button type="button" data-compare-tab="gervais" class="px-4 py-2 text-sm font-semibold border border-gray-200 bg-gray-900 text-white">2710 Gervais</button>
                <button type="button" data-compare-tab="monroe" class="px-4 py-2 text-sm font-semibold border border-gray-200 bg-white text-gray-700">Monroe Road</button>
                <button type="button" data-compare-tab="sugar" class="px-4 py-2 text-sm font-semibold border border-gray-200 bg-white text-gray-700">2422 Sugar Creek</button>
                <button type="button" data-compare-tab="union" class="px-4 py-2 text-sm font-semibold border border-gray-200 bg-white text-gray-700">South Union</button>
            </div>
            {compare_panel("gervais", "2710 Gervais Street — Columbia, SC", "assets/images/portfolio/2710-gervais/before.jpg", "assets/images/portfolio/2710-gervais/after.jpg", "Before", "After", "Pre-renovation facade", "Renovated facade")}
            {compare_panel("monroe", "Monroe Road — Charlotte, NC", "assets/images/portfolio/monroe-road/monroe-road-before.jpg", "assets/images/portfolio/monroe-road/monroe-road-after.jpg", "Before", "After", "Before redevelopment", "After redevelopment")}
            {compare_panel("sugar", "2422 W Sugar Creek — Completed", "assets/images/portfolio/2422-sugar-creek/2422-sugar-creek-before.jpg", "assets/images/portfolio/2422-sugar-creek/2422-sugar-creek-after.jpg", "Before", "After", "Before conversion", "After conversion")}
            {compare_panel("union", "South Union Shopping Center — Concord, NC", "assets/images/portfolio/south-union-shopping-center/south-union-today-aerial.jpg", "assets/images/news/south-union-1.jpg", "Today", "Vision", "Today aerial", "Conceptual rendering", "Conceptual rendering of the planned facade renovation.")}
            <p class="mt-6 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
        </div>
    </section>

    <section class="py-20 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap items-end justify-between gap-4 mb-10" data-reveal>
                <div>
                    <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Featured Portfolio</p>
                    <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Recent Carolinas Assets</h2>
                </div>
                <a href="portfolio.html" class="text-gold-600 hover:text-gold-700 font-semibold">Explore all properties →</a>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6" data-reveal>
                <a href="portfolio/2025-north-davidson.html" class="group block border border-gray-100 overflow-hidden hover:border-gold-500 transition-colors">
                    <img src="assets/images/news/noda-davidson-rendering.webp" alt="2025 North Davidson" class="h-48 w-full object-cover group-hover:scale-105 transition-transform duration-300" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gold-600 font-semibold">Charlotte · NoDa</p><h3 class="mt-1 font-display text-lg font-semibold">2025 North Davidson</h3><p class="mt-2 text-xs text-gray-500">Under Renovation</p></div>
                </a>
                <a href="portfolio/south-union-shopping-center.html" class="group block border border-gray-100 overflow-hidden hover:border-gold-500 transition-colors">
                    <img src="assets/images/portfolio/south-union.jpg" alt="South Union Shopping Center" class="h-48 w-full object-cover group-hover:scale-105 transition-transform duration-300" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gold-600 font-semibold">Concord</p><h3 class="mt-1 font-display text-lg font-semibold">South Union Shopping Center</h3><p class="mt-2 text-xs text-gray-500">Under Renovation</p></div>
                </a>
                <a href="portfolio/lawyers-square.html" class="group block border border-gray-100 overflow-hidden hover:border-gold-500 transition-colors">
                    <img src="assets/images/portfolio/lawyers-square.jpg" alt="Lawyer's Square" class="h-48 w-full object-cover group-hover:scale-105 transition-transform duration-300" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gold-600 font-semibold">Mint Hill</p><h3 class="mt-1 font-display text-lg font-semibold">Lawyer's Square</h3><p class="mt-2 text-xs text-gray-500">Active · 100% Occupied</p></div>
                </a>
                <a href="portfolio/2710-gervais.html" class="group block border border-gray-100 overflow-hidden hover:border-gold-500 transition-colors">
                    <img src="assets/images/portfolio/2710-gervais.jpg" alt="2710 Gervais" class="h-48 w-full object-cover group-hover:scale-105 transition-transform duration-300" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gold-600 font-semibold">Columbia, SC</p><h3 class="mt-1 font-display text-lg font-semibold">2710 Gervais Street</h3><p class="mt-2 text-xs text-gray-500">Active · 100% Leased</p></div>
                </a>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-900 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap items-end justify-between gap-4 mb-8" data-reveal>
                <div>
                    <p class="text-gold-500 text-sm font-semibold tracking-wider uppercase mb-2">Market Context</p>
                    <h2 class="font-display text-3xl font-bold">Carolinas Market Snapshot · Q3 2026</h2>
                </div>
                <a href="markets.html" class="text-gold-500 hover:text-gold-600 text-sm font-semibold">Markets guide →</a>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6" data-reveal>
                <div class="border border-white/10 p-6">
                    <p class="text-3xl font-display font-bold text-gold-500">3.3%</p>
                    <p class="mt-2 text-sm text-gray-300">Charlotte MSA retail vacancy</p>
                    <p class="mt-3 text-xs text-gray-500">Matthews · Q3 2026 · avg asking rent $27.18/SF · avg cap rate 6.87%</p>
                </div>
                <div class="border border-white/10 p-6">
                    <p class="text-3xl font-display font-bold text-gold-500">4.8%</p>
                    <p class="mt-2 text-sm text-gray-300">U.S. retail availability</p>
                    <p class="mt-3 text-xs text-gray-500">CBRE · Q3 2026 · 9.6M SF positive net absorption</p>
                </div>
                <div class="border border-white/10 p-6">
                    <p class="text-3xl font-display font-bold text-gold-500">60%</p>
                    <p class="mt-2 text-sm text-gray-300">Southeast multi-tenant volume from private buyers</p>
                    <p class="mt-3 text-xs text-gray-500">Northmarq · Q3 2026 · vs. 8% for REITs</p>
                </div>
            </div>
            <p class="mt-6 text-xs text-gray-500">Sources linked on our <a class="text-gold-500 hover:underline" href="insights.html">Insights</a> pages. Market statistics are third-party context only and are not Idlewood asset metrics.</p>
        </div>
    </section>

    <section class="section-cream py-20">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div data-reveal>
                <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Footprint</p>
                <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Carolinas Portfolio Map</h2>
                <p class="mt-4 text-gray-600 leading-relaxed">All current portfolio assets are in the Carolinas — Greater Charlotte (Charlotte, Concord, and Mint Hill) and Columbia, SC. Click a marker to open a property page.</p>
                <a href="portfolio.html" class="inline-block mt-6 text-gold-600 hover:text-gold-700 font-semibold">Open the Portfolio Explorer →</a>
            </div>
            <div class="bg-white border border-gray-100 p-4" data-reveal>
                {carolinas_map_svg('data-footprint-teaser data-asset-prefix="" class="w-full h-auto"')}
            </div>
        </div>
    </section>

    <section class="py-20 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap items-end justify-between gap-4 mb-10" data-reveal>
                <div>
                    <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">News &amp; Insights</p>
                    <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Latest from Idlewood</h2>
                </div>
                <div class="flex gap-4 text-sm font-semibold">
                    <a href="news.html" class="text-gold-600 hover:text-gold-700">News</a>
                    <a href="insights.html" class="text-gold-600 hover:text-gold-700">Insights</a>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6" data-reveal>
                <a href="news/noda-north-davidson-retail.html" class="block border border-gray-100 hover:border-gold-500 transition-colors">
                    <img src="assets/images/news/noda-davidson-rendering.webp" alt="" class="h-44 w-full object-cover" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gray-500">October 2026 · News</p><h3 class="mt-2 font-display text-lg font-semibold">NoDa warehouse adaptive reuse</h3></div>
                </a>
                <a href="news/south-union-acquisition.html" class="block border border-gray-100 hover:border-gold-500 transition-colors">
                    <img src="assets/images/news/south-union-1.jpg" alt="" class="h-44 w-full object-cover" loading="lazy">
                    <div class="p-5"><p class="text-xs text-gray-500">August 2026 · News</p><h3 class="mt-2 font-display text-lg font-semibold">South Union Shopping Center acquisition</h3></div>
                </a>
                <a href="insights/carolinas-infill-retail-resilience.html" class="block border border-gray-100 hover:border-gold-500 transition-colors">
                    <div class="h-44 bg-gray-900 flex items-end p-5"><p class="text-gold-500 text-sm font-semibold">Insights</p></div>
                    <div class="p-5"><p class="text-xs text-gray-500">December 2026 · Market</p><h3 class="mt-2 font-display text-lg font-semibold">Why sub-4% vacancy supports Carolinas infill retail</h3></div>
                </a>
            </div>
        </div>
    </section>

    <section id="contact" class="py-20 bg-gray-50">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8" data-reveal>
            <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase mb-3">Contact</p>
            <h2 class="font-display text-3xl md:text-4xl font-bold text-gray-900">Connect With Our Team</h2>
            <p class="mt-4 text-gray-600">211 East Blvd., Charlotte, NC 28203 · <a class="text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a></p>
            <form data-contact-form class="mt-8 bg-white border border-gray-100 p-6 sm:p-8 space-y-0" action="/api/contact" method="post">
                <div class="mb-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1" for="inquiryTypeHome">Inquiry Type</label>
                    <select id="inquiryTypeHome" name="inquiryType" class="w-full border border-gray-300 px-3 py-2">
                        <option>General Inquiry</option>
                        <option>Investor Inquiry</option>
                        <option>Property Acquisition Opportunity</option>
                        <option>Tenant / Leasing Inquiry</option>
                        <option>Partnership Discussion</option>
                        <option>Professional Services</option>
                    </select>
                </div>
                {form_fields("General Inquiry").replace('<input type="hidden" name="inquiryType" value="General Inquiry">', '<!-- inquiry via select -->')}
            </form>
            <p class="mt-4 text-sm"><a href="contact.html" class="text-gold-600 hover:text-gold-700 font-semibold">Open the full contact hub →</a></p>
        </div>
    </section>
"""
    html += footer(prefix)
    html += scripts_end(prefix, ["compare-slider.js", "portfolio.js"])
    # fix duplicate inquiryType - the form_fields still has hidden removed but select is there; ensure form works
    write("index.html", html)


def gen_portfolio():
    prefix = ""
    html = head(
        "Portfolio Explorer | Idlewood Capital",
        "Explore Idlewood Capital's Carolinas retail portfolio with filters, search, and an interactive map.",
        "/portfolio.html",
        prefix,
    )
    html += nav(prefix, "portfolio")
    html += page_hero("Portfolio", "Carolinas Retail Portfolio", "Filter by status, strategy, and market — or explore the interactive footprint map.")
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
            </div>
            <div class="grid grid-cols-1 lg:grid-cols-5 gap-8 mb-10">
                <div class="lg:col-span-2 bg-gray-50 border border-gray-100 p-3">
                    {carolinas_map_svg()}
                </div>
                <div class="lg:col-span-3">
                    <div data-portfolio-grid class="grid grid-cols-1 sm:grid-cols-2 gap-5"></div>
                    <div data-portfolio-table class="hidden overflow-x-auto">
                        <table class="min-w-full text-left">
                            <thead class="text-xs uppercase tracking-wider text-gray-500 border-b border-gray-200">
                                <tr>
                                    <th class="py-3 pr-4">Property</th>
                                    <th class="py-3 pr-4">Market</th>
                                    <th class="py-3 pr-4">Strategy</th>
                                    <th class="py-3 pr-4">Size</th>
                                    <th class="py-3">Status</th>
                                </tr>
                            </thead>
                            <tbody data-portfolio-table-body></tbody>
                        </table>
                    </div>
                    <p data-portfolio-empty class="hidden text-gray-500 text-sm mt-6">No properties match these filters.</p>
                </div>
            </div>
            <p class="text-xs text-gray-500 max-w-3xl">{KORNEGAY_ATTR}</p>
        </div>
    </section>
"""
    html += footer(prefix)
    html += scripts_end(prefix, ["portfolio.js"])
    write("portfolio.html", html)


def gen_strategy():
    prefix = ""
    html = head(
        "Investment Strategy | Idlewood Capital",
        "Idlewood Capital's value-add and redevelopment playbook for Carolinas neighborhood retail.",
        "/strategy.html",
        prefix,
    )
    html += nav(prefix, "strategy")
    html += page_hero(
        "Strategy",
        "Investment Strategy & Value-Add Playbook",
        "Relationship-driven retail investing in the Carolinas — one asset class, two strategies, and a four-stage value-creation lifecycle.",
    )
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-2 gap-12">
            <div data-reveal>
                <h2 class="font-display text-3xl font-bold text-gray-900">Single Asset-Class Thesis</h2>
                <p class="mt-4 text-gray-700 leading-relaxed">We buy multi-tenant neighborhood, community, and strip retail. Relationships are the #1 key to our business — leveraged with brokers, sellers, lenders, tenants, vendors, partners, and investors.</p>
                <p class="mt-4 text-gray-700 leading-relaxed">A local Carolinas footprint keeps us close to the assets we own and the markets we underwrite.</p>
            </div>
            <div class="bg-gray-50 border border-gray-100 p-8" data-reveal>
                <h3 class="font-display text-xl font-semibold text-gray-900 mb-4">Target Deal Profile</h3>
                <ul class="space-y-3 text-sm text-gray-700">
                    <li><strong>Type:</strong> Multi-tenant neighborhood, community, and strip retail</li>
                    <li><strong>Size:</strong> 10,000+ SF</li>
                    <li><strong>Price:</strong> Up to $30,000,000</li>
                    <li><strong>Strategies:</strong> Value-Add, Redevelopment, and Core-Plus</li>
                    <li><strong>Geography:</strong> NC, SC, VA, GA, and TN, plus broader Sunbelt FL and TX</li>
                </ul>
                <a href="acquisitions.html" class="inline-block mt-6 text-gold-600 font-semibold hover:text-gold-700">Full acquisitions criteria →</a>
            </div>
        </div>
    </section>

    <section class="py-16 section-cream" data-accordion>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-8" data-reveal>How We Create Value</h2>
            <div class="space-y-3 max-w-4xl">
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="true" aria-controls="stage-1">
                        <span class="font-display text-lg font-semibold text-gray-900">1. Acquire at a Disciplined Basis</span>
                        <svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <div id="stage-1" class="accordion-panel px-6 pb-5 text-gray-700 text-sm leading-relaxed">Source and underwrite multi-tenant retail with stable in-place cash flow and a clear path to operational and leasing upside — always at a disciplined basis.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-2">
                        <span class="font-display text-lg font-semibold text-gray-900">2. Reposition &amp; Upgrade</span>
                        <svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <div id="stage-2" class="accordion-panel px-6 pb-5 text-gray-700 text-sm leading-relaxed" hidden>Facade, systems, demising, and site improvements that elevate the center for tenants and neighborhood customers.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-3">
                        <span class="font-display text-lg font-semibold text-gray-900">3. Curate &amp; Lease</span>
                        <svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <div id="stage-3" class="accordion-panel px-6 pb-5 text-gray-700 text-sm leading-relaxed" hidden>Thoughtful tenant mix and mark-to-market leasing that strengthen the center's role in its neighborhood.</div>
                </div>
                <div class="bg-white border border-gray-100">
                    <button type="button" class="accordion-trigger w-full flex items-center justify-between text-left px-6 py-4" aria-expanded="false" aria-controls="stage-4">
                        <span class="font-display text-lg font-semibold text-gray-900">4. Stabilize &amp; Hold</span>
                        <svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                    </button>
                    <div id="stage-4" class="accordion-panel px-6 pb-5 text-gray-700 text-sm leading-relaxed" hidden>Hands-on asset management with a long-term ownership mindset across the Carolinas portfolio.</div>
                </div>
            </div>
        </div>
    </section>

    <section class="py-16 bg-white" data-compare-showcase>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-4">Value-Add vs. Redevelopment</h2>
            <p class="text-gray-600 mb-8 max-w-3xl">Side-by-side transformations from the portfolio — leasing and operations upside alongside full redevelopment and adaptive reuse.</p>
            <div class="flex flex-wrap gap-2 mb-6">
                <button type="button" data-compare-tab="va" class="px-4 py-2 text-sm font-semibold border bg-gray-900 text-white">Value-Add · Monroe Road</button>
                <button type="button" data-compare-tab="rd" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">Redevelopment · 2710 Gervais</button>
                <button type="button" data-compare-tab="ar" class="px-4 py-2 text-sm font-semibold border bg-white text-gray-700">Adaptive Reuse · North Davidson</button>
            </div>
            {compare_panel("va", "Monroe Road", "assets/images/portfolio/monroe-road/monroe-road-before.jpg", "assets/images/portfolio/monroe-road/monroe-road-after.jpg", "Before", "After", "Before", "After")}
            {compare_panel("rd", "2710 Gervais", "assets/images/portfolio/2710-gervais/before.jpg", "assets/images/portfolio/2710-gervais/after.jpg", "Before", "After", "Before", "After")}
            {compare_panel("ar", "2025 North Davidson", "assets/images/portfolio/2025-north-davidson/2025-north-davidson-today-before.jpg", "assets/images/news/noda-davidson-rendering.webp", "Today", "Vision", "Today", "Vision", "Conceptual rendering.")}
            <p class="mt-6 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
        </div>
    </section>
"""
    html += footer(prefix)
    html += scripts_end(prefix, ["compare-slider.js"])
    write("strategy.html", html)


if __name__ == "__main__":
    gen_index()
    gen_portfolio()
    gen_strategy()
    print("core pages done")
