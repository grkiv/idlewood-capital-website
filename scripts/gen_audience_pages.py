#!/usr/bin/env python3
"""Generate investors, portal, acquisitions, leasing, markets, about, contact pages."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_expansion import (
    head, nav, footer, scripts_end, page_hero, form_fields,
    southeast_map_svg, carolinas_map_svg, KORNEGAY_ATTR, write, FORM_DISCLAIMER,
)

IMPORTANT = """
            <aside class="mt-16 border border-gray-200 bg-gray-50 p-6 sm:p-8 text-sm text-gray-700 leading-relaxed space-y-4">
                <h2 class="font-display text-xl font-semibold text-gray-900">Important Information</h2>
                <p>This page provides general background on Idlewood Capital's investment approach and is for informational purposes only. Nothing on this website is an offer to sell, or a solicitation of an offer to buy, any security or any interest in any property, or a recommendation of any investment strategy. Idlewood Capital does not offer securities to the public through this website. Any future investment opportunity, if offered, would be made only to qualified investors in a private transaction pursuant to definitive offering documents, which would control over any information here.</p>
                <h3 class="font-semibold text-gray-900 pt-2">Risks &amp; Forward-Looking Statements</h3>
                <p>Real estate investments are illiquid and involve risk, including the possible loss of some or all principal. Statements about plans, strategy, or markets are forward-looking and reflect current views; actual results may differ materially, and Idlewood Capital has no obligation to update them. Information on current or past properties is illustrative only, and past performance does not guarantee future results.</p>
            </aside>
"""


def gen_investors():
    p = ""
    html = head("For Equity Investors | Idlewood Capital", "Partner with Idlewood Capital — background on our Carolinas retail platform for private investors and institutional JV partners.", "/investors.html", p)
    html += nav(p, "investors")
    html += page_hero("Investors", "Partner With Us", "Relationship-driven retail investing in the Carolinas — for private and high-net-worth investors, and for family offices and institutional JV partners.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-8" data-reveal>
                <div class="border-t-4 border-gold-500 p-8 bg-gray-50">
                    <h2 class="font-display text-2xl font-semibold text-gray-900">Private &amp; High-Net-Worth Investors</h2>
                    <p class="mt-4 text-gray-700 leading-relaxed">Individuals and families seeking a relationship-first sponsor focused on neighborhood retail in high-growth Southeastern markets. Connect with our team to request firm background materials.</p>
                </div>
                <div class="border-t-4 border-gray-900 p-8 bg-gray-50">
                    <h2 class="font-display text-2xl font-semibold text-gray-900">Family Offices &amp; Institutional JV Partners</h2>
                    <p class="mt-4 text-gray-700 leading-relaxed">Partners looking for a local Carolinas operator with principal access, clear communication, and a single-asset-class focus on multi-tenant neighborhood, community, and strip retail.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="py-16 section-cream">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-3 gap-8" data-reveal>
            <div>
                <h3 class="font-display text-xl font-semibold text-gray-900">Governance</h3>
                <p class="mt-3 text-sm text-gray-700 leading-relaxed">Direct principal involvement from the founder and managing principal on sourcing, underwriting, and asset decisions.</p>
            </div>
            <div>
                <h3 class="font-display text-xl font-semibold text-gray-900">Alignment</h3>
                <p class="mt-3 text-sm text-gray-700 leading-relaxed">Relationships at every level — brokers, sellers, lenders, tenants, vendors, partners, and investors — with a long-term ownership mindset.</p>
            </div>
            <div>
                <h3 class="font-display text-xl font-semibold text-gray-900">Reporting Discipline</h3>
                <p class="mt-3 text-sm text-gray-700 leading-relaxed">Existing partners receive structured updates. Prospective partners can request information on our reporting cadence through the form below.</p>
            </div>
        </div>
    </section>

    <section class="py-16 bg-white" data-accordion>
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-8">Prospective Partner FAQ</h2>
            <div class="space-y-3">
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="true" aria-controls="faq1"><span class="font-semibold text-gray-900">What does Idlewood invest in?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq1" class="accordion-panel px-5 pb-4 text-sm text-gray-700">Multi-tenant neighborhood, community, and strip retail — primarily across the Carolinas, with a broader Southeast and Sunbelt target geography.</div>
                </div>
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="false" aria-controls="faq2"><span class="font-semibold text-gray-900">Where is the portfolio located?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq2" class="accordion-panel px-5 pb-4 text-sm text-gray-700" hidden>All current portfolio assets are in the Carolinas — Greater Charlotte (Charlotte, Concord, and Mint Hill) and Columbia, SC.</div>
                </div>
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="false" aria-controls="faq3"><span class="font-semibold text-gray-900">How do I request firm materials?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq3" class="accordion-panel px-5 pb-4 text-sm text-gray-700" hidden>Use the form on this page. Our team reviews inquiries personally and can share appropriate firm background materials when relevant.</div>
                </div>
                <div class="border border-gray-200">
                    <button type="button" class="accordion-trigger w-full flex justify-between items-center text-left px-5 py-4" aria-expanded="false" aria-controls="faq4"><span class="font-semibold text-gray-900">How do current investors reach the team?</span><svg class="accordion-chevron w-5 h-5 text-gold-600 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg></button>
                    <div id="faq4" class="accordion-panel px-5 pb-4 text-sm text-gray-700" hidden>Existing investors can use the <a class="text-gold-600" href="investor-portal.html">Investor Portal</a> inquiry page or email <a class="text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a>.</div>
                </div>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-4">Firm Materials</h2>
            <p class="text-gray-600 max-w-3xl mb-8">Platform overview and broker buy-box materials are available by request. Submitting the form does not create an investor relationship.</p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
                <div class="bg-white border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Q4 2026</p>
                    <h3 class="mt-2 font-display text-xl font-semibold">Platform Overview</h3>
                    <p class="mt-2 text-sm text-gray-600">Request-gated firm overview for prospective partners.</p>
                </div>
                <div class="bg-white border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Broker</p>
                    <h3 class="mt-2 font-display text-xl font-semibold">Buy Box Tear Sheet</h3>
                    <p class="mt-2 text-sm text-gray-600">Also available on our <a class="text-gold-600" href="acquisitions-criteria.html">acquisitions criteria</a> page.</p>
                </div>
            </div>
            <div class="max-w-2xl bg-white border border-gray-200 p-6 sm:p-8">
                <h3 class="font-display text-2xl font-semibold text-gray-900 mb-6">Connect With Our Team</h3>
                <form data-contact-form action="/api/contact" method="post">
                    {form_fields("Investor Inquiry", extra_html='''
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1">Investor type</label>
                    <select data-pack="Investor type" class="w-full border border-gray-300 px-3 py-2">
                        <option value="">Select…</option>
                        <option>Private / High-Net-Worth</option>
                        <option>Family Office</option>
                        <option>Institutional JV Partner</option>
                        <option>Other</option>
                    </select>
                </div>
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1">Materials requested</label>
                    <select data-pack="Materials requested" class="w-full border border-gray-300 px-3 py-2">
                        <option value="">Select…</option>
                        <option>Q4 2026 Platform Overview</option>
                        <option>Broker Buy Box</option>
                        <option>General introduction</option>
                    </select>
                </div>''')}
                </form>
            </div>
            {IMPORTANT}
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("investors.html", html)


def gen_portal():
    p = ""
    html = head("Investor Portal | Idlewood Capital", "Existing investors — request portal access or send an inquiry to the Idlewood Capital team.", "/investor-portal.html", p)
    html += nav(p, "investors")
    html += page_hero("Existing Investors", "Portal Access &amp; Inquiries", "Current partners can request portal access or reach the team directly. This page does not host offering materials.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8" data-reveal>
            <p class="text-gray-700 leading-relaxed">If you are an existing Idlewood Capital investor, use the form below to request portal access or ask a question. Portal vendor and login details: <strong>[TO CONFIRM: portal vendor, if any]</strong>.</p>
            <p class="mt-4 text-sm text-gray-600">Prospective partners should visit <a class="text-gold-600 font-semibold" href="investors.html">Partner With Us</a> instead.</p>
            <form data-contact-form class="mt-10 border border-gray-200 p-6 sm:p-8" action="/api/contact" method="post">
                {form_fields("Investor Inquiry", extra_html='''
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1">Request type</label>
                    <select data-pack="Request type" class="w-full border border-gray-300 px-3 py-2">
                        <option>Portal access request</option>
                        <option>Existing investor inquiry</option>
                        <option>Reporting question</option>
                    </select>
                </div>''')}
            </form>
            <p class="mt-8 text-sm text-gray-500">211 East Blvd., Charlotte, NC 28203 · <a class="text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a></p>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("investor-portal.html", html)


def gen_acquisitions():
    p = ""
    html = head("Acquisitions | Idlewood Capital", "Idlewood Capital buy box for brokers and sellers — multi-tenant neighborhood retail across the Southeast and Sunbelt.", "/acquisitions.html", p)
    html += nav(p, "acquisitions")
    html += page_hero("Acquisitions", "For Brokers &amp; Sellers", "We buy multi-tenant neighborhood, community, and strip retail — reviewed directly by principals.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-12">
                <div data-reveal>
                    <h2 class="font-display text-3xl font-bold text-gray-900 mb-6">Buy Box</h2>
                    <dl class="space-y-4 text-sm">
                        <div><dt class="font-semibold text-gold-700">Property Type</dt><dd class="text-gray-700 mt-1">Multi-tenant neighborhood, community, and strip retail centers</dd></div>
                        <div><dt class="font-semibold text-gold-700">Size</dt><dd class="text-gray-700 mt-1">10,000+ SF</dd></div>
                        <div><dt class="font-semibold text-gold-700">Price</dt><dd class="text-gray-700 mt-1">Up to $30,000,000</dd></div>
                        <div><dt class="font-semibold text-gold-700">Strategy</dt><dd class="text-gray-700 mt-1">Value-Add, Redevelopment, and Core-Plus</dd></div>
                        <div><dt class="font-semibold text-gold-700">Geography</dt><dd class="text-gray-700 mt-1">Core Southeast: NC, SC, VA, GA, and TN. Broader Sunbelt: FL and TX.</dd></div>
                        <div><dt class="font-semibold text-gold-700">Exclusions</dt><dd class="text-gray-700 mt-1">Malls, typical single-tenant net lease, standalone office, industrial, and multifamily</dd></div>
                    </dl>
                    <a href="acquisitions-criteria.html" class="inline-block mt-8 text-gold-600 font-semibold hover:text-gold-700">Printable criteria tear sheet →</a>
                </div>
                <div data-reveal>{southeast_map_svg()}</div>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-3">Does Your Deal Fit?</h2>
            <p class="text-gray-600 mb-8">Quick-check for brokers and sellers. Every opportunity still receives a personal principal review.</p>
            <form data-deal-fit data-deal-fit-form="#deal-submission-form" class="bg-white border border-gray-200 p-6 sm:p-8 grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                    <label class="block text-sm font-medium mb-1">Property type</label>
                    <select name="fitType" required class="w-full border border-gray-300 px-3 py-2">
                        <option value="neighborhood">Neighborhood retail</option>
                        <option value="community">Community retail</option>
                        <option value="strip">Strip retail</option>
                        <option value="mall">Mall</option>
                        <option value="stnl">Typical STNL</option>
                        <option value="office">Standalone office</option>
                        <option value="industrial">Industrial</option>
                        <option value="multifamily">Multifamily</option>
                    </select>
                </div>
                <div>
                    <label class="block text-sm font-medium mb-1">Size (SF)</label>
                    <input name="fitSf" type="number" min="0" required class="w-full border border-gray-300 px-3 py-2" placeholder="e.g. 25000">
                </div>
                <div>
                    <label class="block text-sm font-medium mb-1">State</label>
                    <select name="fitState" required class="w-full border border-gray-300 px-3 py-2">
                        <option value="NC">North Carolina</option>
                        <option value="SC">South Carolina</option>
                        <option value="VA">Virginia</option>
                        <option value="GA">Georgia</option>
                        <option value="TN">Tennessee</option>
                        <option value="FL">Florida</option>
                        <option value="TX">Texas</option>
                        <option value="OTHER">Other</option>
                    </select>
                </div>
                <div>
                    <label class="block text-sm font-medium mb-1">Indicative price (optional)</label>
                    <input name="fitPrice" type="text" class="w-full border border-gray-300 px-3 py-2" placeholder="e.g. 12500000">
                </div>
                <div class="sm:col-span-2">
                    <button type="submit" class="px-6 py-3 bg-gray-900 text-white font-semibold hover:bg-gray-800">Check Fit</button>
                </div>
                <div class="sm:col-span-2" data-deal-fit-result hidden></div>
            </form>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-10 text-center">How We Work With Brokers &amp; Sellers</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                <div class="text-center p-6"><p class="text-gold-600 font-display text-4xl font-bold">1</p><h3 class="mt-3 font-semibold text-gray-900">Share the Opportunity</h3><p class="mt-2 text-sm text-gray-600">Send a brief package or use the deal submission form below.</p></div>
                <div class="text-center p-6"><p class="text-gold-600 font-display text-4xl font-bold">2</p><h3 class="mt-3 font-semibold text-gray-900">Principal Review</h3><p class="mt-2 text-sm text-gray-600">Direct review by Idlewood principals — no investment-committee layers between you and the decision-makers.</p></div>
                <div class="text-center p-6"><p class="text-gold-600 font-display text-4xl font-bold">3</p><h3 class="mt-3 font-semibold text-gray-900">Clear Next Steps</h3><p class="mt-2 text-sm text-gray-600">We follow up with interest, clarifying questions, or a polite pass.</p></div>
            </div>
        </div>
    </section>

    <section class="py-12 bg-gray-900 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-wrap items-center justify-between gap-6">
            <div>
                <h2 class="font-display text-2xl font-bold">Off-Market Seller Callout</h2>
                <p class="mt-2 text-gray-300 max-w-2xl">Selling a neighborhood retail center quietly? We welcome confidential conversations with owners and their advisors.</p>
            </div>
            <a href="#deal-submission-form" class="px-6 py-3 bg-gradient-to-r from-gold-500 to-gold-600 font-semibold">Start a Conversation</a>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-6">Deal Submission</h2>
            <form id="deal-submission-form" data-contact-form class="bg-white border border-gray-200 p-6 sm:p-8" action="/api/contact" method="post">
                {form_fields("Property Acquisition Opportunity", extra_html='''
                <div class="mt-4 grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Company</label>
                        <input data-pack="Company" class="w-full border border-gray-300 px-3 py-2" type="text">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Property address</label>
                        <input data-pack="Property address" class="w-full border border-gray-300 px-3 py-2" type="text">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Size (SF)</label>
                        <input data-pack="Size (SF)" class="w-full border border-gray-300 px-3 py-2" type="text">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Asking price (optional)</label>
                        <input data-pack="Asking price" class="w-full border border-gray-300 px-3 py-2" type="text">
                    </div>
                </div>''')}
            </form>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p, ["deal-fit.js"])
    write("acquisitions.html", html)


def gen_criteria():
    p = ""
    html = head("Acquisitions Criteria Tear Sheet | Idlewood Capital", "Printable one-page Idlewood Capital acquisitions criteria for brokers and sellers.", "/acquisitions-criteria.html", p)
    html += nav(p, "acquisitions")
    html += f"""
    <section class="py-28 print-sheet">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="no-print mb-8 flex flex-wrap gap-3">
                <button type="button" onclick="window.print()" class="px-5 py-2.5 bg-gray-900 text-white font-semibold">Print / Save PDF</button>
                <a href="acquisitions.html" class="px-5 py-2.5 border border-gray-300 font-semibold text-gray-700">Back to Acquisitions</a>
            </div>
            <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase">Idlewood Capital</p>
            <h1 class="font-display text-3xl font-bold text-gray-900 mt-2">Acquisitions Criteria</h1>
            <p class="mt-2 text-gray-600">Multi-tenant neighborhood retail · Southeast &amp; Sunbelt</p>
            <dl class="mt-10 space-y-5 text-sm border-t border-gray-200 pt-6">
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Property Type</dt><dd class="col-span-2 text-gray-700">Multi-tenant neighborhood, community, and strip retail</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Size</dt><dd class="col-span-2 text-gray-700">10,000+ SF</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Price</dt><dd class="col-span-2 text-gray-700">Up to $30,000,000</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Strategy</dt><dd class="col-span-2 text-gray-700">Value-Add, Redevelopment, and Core-Plus</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Core States</dt><dd class="col-span-2 text-gray-700">NC, SC, VA, GA, and TN</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Broader Sunbelt</dt><dd class="col-span-2 text-gray-700">FL and TX</dd></div>
                <div class="grid grid-cols-3 gap-4"><dt class="font-semibold text-gray-900">Exclusions</dt><dd class="col-span-2 text-gray-700">Malls, typical STNL, standalone office, industrial, and multifamily</dd></div>
            </dl>
            <div class="mt-10 pt-6 border-t border-gray-200 text-sm text-gray-700">
                <p><strong>Contact</strong> · 211 East Blvd., Charlotte, NC 28203 · info@idlewoodcapital.com</p>
                <p class="mt-2">Direct principal review. Submit opportunities at idlewoodcapital.com/acquisitions.html</p>
            </div>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("acquisitions-criteria.html", html)


def gen_leasing():
    p = ""
    html = head("Retail Leasing | Idlewood Capital", "Market-ready retail suites at Idlewood Capital centers in Charlotte and Concord.", "/leasing.html", p)
    html += nav(p, "leasing")
    html += page_hero("Leasing", "Retail Leasing / For Tenants", "Neighborhood locations, renovated storefronts, and adaptive-reuse character across the Carolinas portfolio.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-8">Market-Ready Opportunities</h2>
            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6" data-reveal>
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Charlotte · NoDa</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/2025-north-davidson.html">2025 N Davidson</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Four renovated retail bays of roughly 2,000 SF each (~8,000 SF total), combinable to ~4,000 SF. Shell renovation underway targeting 1Q 2027 delivery.</p>
                </article>
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Charlotte · Derita</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/derita-plaza.html">Derita Plaza</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Vacant inline space at 2813–2815 — approximately 5,600 SF available.</p>
                </article>
                <article class="border border-gray-200 p-6">
                    <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">Concord</p>
                    <h3 class="mt-2 font-display text-xl font-semibold"><a class="hover:text-gold-600" href="portfolio/south-union-shopping-center.html">South Union Shopping Center</a></h3>
                    <p class="mt-3 text-sm text-gray-700 leading-relaxed">Food Lion-anchored center (~80,184 SF) with active lease-up suites — inquire for availability.</p>
                </article>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-6">Fully Leased — Join Waitlist</h2>
            <p class="text-gray-600 mb-8 max-w-3xl">These centers are fully leased. Join the waitlist if you would like to be contacted when space becomes available.</p>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
                <a href="portfolio/lawyers-square.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold text-gray-900">Lawyer's Square</p><p class="text-xs text-gray-500 mt-1">Mint Hill · Fully Leased</p></a>
                <a href="portfolio/8910-south-tryon.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold text-gray-900">8910 South Tryon</p><p class="text-xs text-gray-500 mt-1">Steele Creek · Fully Leased</p></a>
                <a href="portfolio/2710-gervais.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold text-gray-900">2710 Gervais Street</p><p class="text-xs text-gray-500 mt-1">Columbia, SC · Fully Leased</p></a>
                <a href="portfolio/monroe-road.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold text-gray-900">Monroe Road</p><p class="text-xs text-gray-500 mt-1">Oakhurst · Fully Leased</p></a>
                <a href="portfolio/city-green.html" class="bg-white border border-gray-200 p-5 hover:border-gold-500"><p class="font-semibold text-gray-900">City Green</p><p class="text-xs text-gray-500 mt-1">Uptown · Fully Leased</p></a>
            </div>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 lg:grid-cols-2 gap-12">
            <div>
                <h2 class="font-display text-3xl font-bold text-gray-900 mb-4">Tenant Mix Highlights</h2>
                <p class="text-gray-700 leading-relaxed">Centers in the portfolio include national and local retail, food, and service concepts — for example Food Lion at South Union, and Salons by JC and Melrose Market at 2710 Gervais. Tenant names are listed as occupants of the properties.</p>
                <h3 class="mt-10 font-display text-2xl font-semibold text-gray-900">Landlord Approach</h3>
                <p class="mt-3 text-gray-700 leading-relaxed">We focus on neighborhood-serving retail with hands-on ownership, clear communication, and spaces designed for operators who want to be part of the community fabric.</p>
            </div>
            <div class="border border-gray-200 p-6 sm:p-8">
                <h3 class="font-display text-2xl font-semibold mb-6">Leasing Inquiry</h3>
                <form data-contact-form action="/api/contact" method="post">
                    {form_fields("Tenant / Leasing Inquiry", extra_html='''
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1">Property of interest</label>
                    <select data-pack="Property of interest" class="w-full border border-gray-300 px-3 py-2">
                        <option>2025 N Davidson</option>
                        <option>Derita Plaza (2813–2815)</option>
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
                    <label class="block text-sm font-medium text-gray-700 mb-1">Approximate SF needed</label>
                    <input data-pack="Approximate SF needed" class="w-full border border-gray-300 px-3 py-2" type="text">
                </div>''')}
                </form>
            </div>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("leasing.html", html)


def gen_markets():
    p = ""
    html = head("Carolinas Markets | Idlewood Capital", "Greater Charlotte and Columbia, SC market guide with Idlewood Capital portfolio links and verified public market context.", "/markets.html", p)
    html += nav(p, "markets")
    html += page_hero("Markets", "Carolinas Markets &amp; Submarket Guide", "Greater Charlotte and Columbia, SC — where Idlewood owns and operates neighborhood retail.")
    html += f"""
    <section class="py-16 bg-white" data-contact-tabs>
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-wrap gap-2 mb-10" role="tablist">
                <button type="button" data-tab="clt" class="px-4 py-2 text-sm font-semibold bg-gray-900 text-white">Greater Charlotte</button>
                <button type="button" data-tab="cae" class="px-4 py-2 text-sm font-semibold bg-white text-gray-700 border border-gray-200">Columbia, SC</button>
            </div>

            <div data-tab-panel="clt">
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-10">
                    <div>
                        <h2 class="font-display text-3xl font-bold text-gray-900">Greater Charlotte</h2>
                        <p class="mt-4 text-gray-700 leading-relaxed">Charlotte MSA retail vacancy stood at 3.3% in Q3 2026, with average asking rent of $27.18/SF and an average cap rate of 6.87% (Matthews, Q3 2026). Cap rates have been compressing for seven straight quarters.</p>
                        <p class="mt-3 text-xs text-gray-500">Source: Matthews Charlotte Retail Market Report Q3 2026.</p>
                    </div>
                    <div class="bg-gray-50 border border-gray-100 p-4">{carolinas_map_svg('data-footprint-teaser data-asset-prefix="" class="w-full h-auto"')}</div>
                </div>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Plaza Midwood</h3><p class="mt-2 text-sm text-gray-700">Established Charlotte neighborhood corridor. In December 2026, Esen &amp; Republic broke ground on 700 Central Avenue (370 residential units plus ground-floor retail). Idlewood: <a class="text-gold-600" href="portfolio/central-ave.html">Central Avenue</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">NoDa</h3><p class="mt-2 text-sm text-gray-700">Arts district with LYNX Blue Line access. Idlewood: <a class="text-gold-600" href="portfolio/2025-north-davidson.html">2025 North Davidson</a> and <a class="text-gold-600" href="portfolio/noda-tryon-land.html">NoDa Tryon Land</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Oakhurst</h3><p class="mt-2 text-sm text-gray-700">Neighborhood retail along Monroe Road. Idlewood: <a class="text-gold-600" href="portfolio/monroe-road.html">Monroe Road</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Steele Creek</h3><p class="mt-2 text-sm text-gray-700">South Tryon corridor neighborhood strip retail. Idlewood: <a class="text-gold-600" href="portfolio/8910-south-tryon.html">8910 South Tryon</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Derita</h3><p class="mt-2 text-sm text-gray-700">Near future LYNX Red Line access. Idlewood: <a class="text-gold-600" href="portfolio/derita-plaza.html">Derita Plaza</a> and completed <a class="text-gold-600" href="portfolio/2422-sugar-creek.html">2422 W Sugar Creek</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Uptown</h3><p class="mt-2 text-sm text-gray-700">CBD retail near Spectrum Center. Idlewood: <a class="text-gold-600" href="portfolio/city-green.html">City Green</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Concord / Cabarrus</h3><p class="mt-2 text-sm text-gray-700">In December 2026, Christenbury Corners (Sprouts-anchored, 100% leased) sold for $32.3M per Traded — illustrating institutional interest in Concord retail. Idlewood: <a class="text-gold-600" href="portfolio/south-union-shopping-center.html">South Union Shopping Center</a>.</p></article>
                    <article class="border border-gray-200 p-6"><h3 class="font-display text-xl font-semibold">Mint Hill</h3><p class="mt-2 text-sm text-gray-700">Eastern Charlotte suburb with anchored neighborhood retail. Idlewood: <a class="text-gold-600" href="portfolio/lawyers-square.html">Lawyer's Square</a>.</p></article>
                </div>
            </div>

            <div data-tab-panel="cae" class="hidden">
                <h2 class="font-display text-3xl font-bold text-gray-900 mb-4">Columbia, SC</h2>
                <p class="text-gray-700 leading-relaxed max-w-3xl mb-8">Gervais Street / Forest Hills / Melrose Heights — an established corridor roughly one mile from Downtown Columbia. Melrose Market opened at 2710 Gervais Street earlier in 2026. Separately, Clarion Partners acquired Harbison Center in Columbia in December 2026, underscoring continued institutional retail investment in the market.</p>
                <article class="border border-gray-200 p-6 max-w-xl"><h3 class="font-display text-xl font-semibold">Gervais Street Corridor</h3><p class="mt-2 text-sm text-gray-700">Idlewood: <a class="text-gold-600" href="portfolio/2710-gervais.html">2710 Gervais Street</a> — fully renovated and 100% leased.</p></article>
            </div>
            <p class="mt-10 text-xs text-gray-500 max-w-3xl">Submarket statistics are shown only where publicly sourced and dated. Where no submarket figure is available, positioning is qualitative. {KORNEGAY_ATTR}</p>
        </div>
    </section>
"""
    # Fix: markets page uses data-contact-tabs which remaps inquiryType - better use custom tab JS.
    # site.js initContactTabs maps investor/broker/leasing/general. Our tabs are clt/cae - activate still works for show/hide panels, inquiryType map just won't match. OK.
    html += footer(p)
    html += scripts_end(p, ["portfolio.js"])
    write("markets.html", html)


def gen_about():
    p = ""
    html = head("About Idlewood Capital", "Our story, timeline, and team — relationship-driven retail investing in the Carolinas since 2016.", "/about.html", p)
    html += nav(p, "about")
    html += page_hero("About", "Our Story, Timeline &amp; Team", "Idlewood Capital is a Charlotte-based retail investment platform. We acquire, reposition, and manage multi-tenant neighborhood, community, and strip retail.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8" data-reveal>
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-6">Firm Story</h2>
            <p class="text-gray-700 leading-relaxed">Relationships are the #1 key to our business. We leverage them at every level: brokers, sellers, lenders, tenants, vendors, partners, and investors. Idlewood Capital was formed in January 2025 to focus full time on building a retail investment platform across the Carolinas and Southeast.</p>
            <p class="mt-4 text-xs text-gray-500">{KORNEGAY_ATTR}</p>
        </div>
    </section>

    <section class="py-16 section-cream">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-10">2016–2026 Timeline</h2>
            <ol class="relative border-l border-gold-500/40 space-y-8 ml-3">
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">Mar 2016</p><p class="font-semibold text-gray-900 mt-1">Kornegay Capital founded</p><p class="text-sm text-gray-600 mt-1">George leaves The Nichols Company and starts Kornegay Capital, combining brokerage with investing as a principal.</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">Dec 2016</p><p class="font-semibold text-gray-900 mt-1">City Green acquired</p><p class="text-sm text-gray-600 mt-1">Retail condo in Uptown Charlotte — still owned.</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">2019</p><p class="font-semibold text-gray-900 mt-1">Statesville Avenue exit · 2422 W Sugar Creek acquired</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">2020</p><p class="font-semibold text-gray-900 mt-1">Monroe Road acquired · Birdsong land assemblage completed</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">2021</p><p class="font-semibold text-gray-900 mt-1">Birdsong assemblage and 2422 W Sugar Creek sold</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">Jan 2025</p><p class="font-semibold text-gray-900 mt-1">Idlewood Capital formed</p><p class="text-sm text-gray-600 mt-1">Existing deals move under Idlewood.</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">2025–26</p><p class="font-semibold text-gray-900 mt-1">Five retail acquisitions</p><p class="text-sm text-gray-600 mt-1">Derita Plaza (plus adjacent building), Lawyer's Square, 8910 S Tryon, South Union, and 2025 N Davidson.</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">Sep 2026</p><p class="font-semibold text-gray-900 mt-1">Kevin Kornegay joins Idlewood Capital</p></li>
                <li class="pl-8"><p class="text-xs font-semibold text-gold-600">Today</p><p class="font-semibold text-gray-900 mt-1">10 active properties across the Carolinas</p></li>
            </ol>
        </div>
    </section>

    <section class="py-16 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-10">Team</h2>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-10 max-w-4xl">
                <article class="flex flex-col sm:flex-row gap-6">
                    <img src="assets/images/team/george-headshot.jpg" alt="George Kornegay" width="480" height="600" class="w-40 h-48 object-cover">
                    <div>
                        <h3 class="font-display text-2xl font-semibold text-gray-900">George Kornegay</h3>
                        <p class="text-gold-600 text-sm font-semibold mt-1">Founder and Managing Principal</p>
                        <p class="mt-3 text-sm text-gray-700 leading-relaxed">As a broker at The Nichols Company, George identified investment opportunities for clients and saw firsthand how they were capitalized. In March 2016 he founded Kornegay Capital, combining brokerage with investing as a principal, and made his first acquisition, City Green, that December. In January 2025 he founded Idlewood Capital to focus full time on building a retail investment platform.</p>
                        <a class="inline-block mt-3 text-sm text-gold-600 font-semibold" href="https://www.linkedin.com/in/georgekornegay" rel="noopener noreferrer" target="_blank">LinkedIn</a>
                    </div>
                </article>
                <article class="flex flex-col sm:flex-row gap-6">
                    <img src="assets/images/team/kevin-kornegay.jpg" alt="Kevin Kornegay" width="480" height="600" class="w-40 h-48 object-cover">
                    <div>
                        <h3 class="font-display text-2xl font-semibold text-gray-900">Kevin Kornegay</h3>
                        <p class="text-gold-600 text-sm font-semibold mt-1">Idlewood Capital</p>
                        <p class="mt-3 text-sm text-gray-700 leading-relaxed">Joined September 2026.</p>
                        <p class="mt-2 text-sm text-gray-500 italic">[Bio to confirm with George]</p>
                    </div>
                </article>
            </div>
        </div>
    </section>

    <section class="py-16 bg-gray-50">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <h2 class="font-display text-3xl font-bold text-gray-900 mb-6">Realized Investments</h2>
            <p class="text-xs text-gray-500 mb-6">{KORNEGAY_ATTR}</p>
            <ul class="space-y-4">
                <li class="border-b border-gray-200 pb-4"><p class="font-semibold text-gray-900">Monroe Road — recapitalization (2025)</p><p class="text-sm text-gray-600 mt-1">Charlotte · Oakhurst · capital event (property remains in the active portfolio)</p></li>
                <li class="border-b border-gray-200 pb-4"><p class="font-semibold text-gray-900">2422 W Sugar Creek</p><p class="text-sm text-gray-600 mt-1">Charlotte · Derita · sold December 2021</p></li>
                <li class="border-b border-gray-200 pb-4"><p class="font-semibold text-gray-900">Birdsong Land Assemblage</p><p class="text-sm text-gray-600 mt-1">NoDa · sold November 2021</p></li>
                <li class="border-b border-gray-200 pb-4"><p class="font-semibold text-gray-900">Statesville Avenue</p><p class="text-sm text-gray-600 mt-1">Covered land · sold December 2019</p></li>
            </ul>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("about.html", html)


def gen_contact():
    p = ""
    html = head("Contact | Idlewood Capital", "Contact Idlewood Capital — equity investor, broker, leasing, and general inquiries.", "/contact.html", p)
    html += nav(p, "contact")
    html += page_hero("Contact", "Contact Hub", "Choose an inquiry type below. We respond from info@idlewoodcapital.com.")
    html += f"""
    <section class="py-16 bg-white">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8" data-contact-tabs>
            <div class="flex flex-wrap gap-2 mb-8" role="tablist">
                <button type="button" data-tab="investor" class="px-4 py-2 text-sm font-semibold bg-gray-900 text-white">Equity Investor</button>
                <button type="button" data-tab="broker" class="px-4 py-2 text-sm font-semibold bg-white text-gray-700 border border-gray-200">Broker / Acquisitions</button>
                <button type="button" data-tab="leasing" class="px-4 py-2 text-sm font-semibold bg-white text-gray-700 border border-gray-200">Retail Leasing</button>
                <button type="button" data-tab="general" class="px-4 py-2 text-sm font-semibold bg-white text-gray-700 border border-gray-200">General Inquiry</button>
            </div>
            <div data-tab-panel="investor" class="mb-6 text-sm text-gray-600">For prospective and existing equity partners. You can also visit <a class="text-gold-600" href="investors.html">Partner With Us</a>.</div>
            <div data-tab-panel="broker" class="mb-6 text-sm text-gray-600 hidden">For deal submissions and off-market conversations. See also <a class="text-gold-600" href="acquisitions.html">Acquisitions</a>.</div>
            <div data-tab-panel="leasing" class="mb-6 text-sm text-gray-600 hidden">For suite inquiries and waitlist requests. See also <a class="text-gold-600" href="leasing.html">Leasing</a>.</div>
            <div data-tab-panel="general" class="mb-6 text-sm text-gray-600 hidden">Media, vendors, and other inquiries.</div>
            <form data-contact-form class="border border-gray-200 p-6 sm:p-8" action="/api/contact" method="post">
                <input type="hidden" name="inquiryType" id="inquiryType" value="Investor Inquiry">
                {form_fields("Investor Inquiry").replace('<input type="hidden" name="inquiryType" value="Investor Inquiry">', '<!-- inquiryType set by tabs -->')}
            </form>
            <div class="mt-10 text-sm text-gray-700">
                <p class="font-semibold text-gray-900">Office</p>
                <p class="mt-1">211 East Blvd., Charlotte, NC 28203</p>
                <p class="mt-2"><a class="text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a></p>
            </div>
        </div>
    </section>
"""
    html += footer(p)
    html += scripts_end(p)
    write("contact.html", html)


if __name__ == "__main__":
    gen_investors()
    gen_portal()
    gen_acquisitions()
    gen_criteria()
    gen_leasing()
    gen_markets()
    gen_about()
    gen_contact()
    print("audience pages done")
