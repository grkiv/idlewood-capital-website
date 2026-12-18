#!/usr/bin/env python3
"""Generate insights, news, legal, 404, sitemap, robots; upgrade news pages."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_expansion import (
    head, nav, footer, scripts_end, page_hero, form_fields, write, DISCLAIMER, KORNEGAY_ATTR,
)

ROOT = Path(__file__).resolve().parents[1]


def article_shell(prefix, title, desc, path, eyebrow, hed, dek, body, related=""):
    html = head(title, desc, path, prefix)
    html += nav(prefix, "insights" if "/insights" in path or path.endswith("insights.html") else "home")
    html += f"""
    <article class="pt-32 pb-20">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
            <p class="text-gold-600 text-sm font-semibold tracking-wider uppercase">{eyebrow}</p>
            <h1 class="mt-3 font-display text-3xl md:text-4xl font-bold text-gray-900 leading-tight">{hed}</h1>
            <p class="mt-4 text-lg text-gray-600">{dek}</p>
            <div class="mt-10 prose-idlewood text-gray-700 leading-relaxed space-y-5 text-base">
                {body}
            </div>
            {related}
            <div class="mt-12 border-t border-gray-200 pt-8">
                <a href="{prefix}contact.html" class="inline-flex px-6 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold">Contact Our Team</a>
            </div>
        </div>
    </article>
"""
    html += footer(prefix)
    html += scripts_end(prefix)
    return html


def gen_insights_hub():
    p = ""
    cards = [
        ("insights/carolinas-infill-retail-resilience.html", "Market", "Why Sub-4% Vacancy Makes Carolinas Infill Retail Resilient", "Charlotte MSA vacancy at 3.3% and tight U.S. retail availability — what it means for neighborhood centers."),
        ("insights/southeast-grocer-capex-tailwinds.html", "Grocers", "Follow the Grocers: What $250M+ in Southeast Capex Means", "Harris Teeter modernization and new-store announcements as a signal for neighborhood retail."),
        ("insights/private-operator-edge-strip-retail.html", "Operators", "The Private-Operator Edge in Southeast Strip Retail", "Private buyers captured 60% of Southeast multi-tenant volume in Q3 2026."),
        ("insights/adaptive-reuse-neighborhood-retail.html", "Adaptive Reuse", "Adaptive Reuse in Neighborhood Retail", "Giving an old NoDa warehouse a second life as multitenant retail."),
    ]
    grid = "".join(
        f'''<a href="{href}" class="block border border-gray-200 p-6 hover:border-gold-500 transition-colors">
                <p class="text-xs font-semibold uppercase tracking-wider text-gold-600">{cat}</p>
                <h2 class="mt-2 font-display text-xl font-semibold text-gray-900">{title}</h2>
                <p class="mt-3 text-sm text-gray-600">{dek}</p>
            </a>'''
        for href, cat, title, dek in cards
    )
    html = head("Insights | Idlewood Capital", "Carolinas retail market insights from Idlewood Capital — vacancy, grocers, private operators, and adaptive reuse.", "/insights.html", p)
    html += nav(p, "insights")
    html += page_hero("Insights", "Market Insights", "Sourced, dated perspectives on Carolinas and Southeast neighborhood retail.")
    html += f'<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-2 gap-6">{grid}</div></section>'
    html += footer(p)
    html += scripts_end(p)
    write("insights.html", html)


def gen_insight_articles():
    p = "../"
    # 1
    body = """
                <p>Neighborhood retail in the Carolinas continues to benefit from structurally tight vacancy. According to Matthews' Charlotte Retail Market Report for Q3 2026, Charlotte MSA retail vacancy stood at <strong>3.3%</strong>, with average asking rent of <strong>$27.18/SF</strong> and an average cap rate of <strong>6.87%</strong>. Matthews notes that Charlotte cap rates have been compressing for seven consecutive quarters.</p>
                <p>Nationally, CBRE's Q3 2026 U.S. Retail Market Report recorded <strong>9.6 million SF</strong> of positive net absorption — the fifth straight positive quarter — with neighborhood, community, and strip centers leading at <strong>2.4 million SF</strong>. Overall retail availability declined to <strong>4.8%</strong>.</p>
                <p>For operators focused on infill neighborhood, community, and strip retail, sub-4% metro vacancy supports a disciplined basis for acquiring centers with leasing and operational upside rather than relying on speculative new supply.</p>
                <h2 class="font-display text-2xl font-semibold text-gray-900 pt-4">Sources</h2>
                <ul class="list-disc pl-5 space-y-2 text-sm">
                    <li>Matthews — Charlotte Retail Market Report Q3 2026 (checked 2026-12-18): <a class="text-gold-600" href="https://www.matthews.com/insights/charlotte-retail-market-report-q3-2026" rel="noopener noreferrer" target="_blank">matthews.com</a></li>
                    <li>CBRE — Q3 2026 U.S. Retail Market Report (checked 2026-12-18): <a class="text-gold-600" href="https://www.cbre.com/insights/figures/q3-2026-us-retail-market-report" rel="noopener noreferrer" target="_blank">cbre.com</a></li>
                </ul>
"""
    related = """
            <div class="mt-10 border border-gray-200 p-5">
                <p class="text-sm font-semibold text-gray-900 mb-2">Related portfolio</p>
                <a class="text-gold-600 text-sm" href="../portfolio.html">Explore Carolinas properties →</a>
            </div>"""
    write(
        "insights/carolinas-infill-retail-resilience.html",
        article_shell(
            p,
            "Carolinas Infill Retail Resilience | Idlewood Insights",
            "Why sub-4% vacancy supports Carolinas infill retail — Matthews Q3 2026 and CBRE Q3 2026.",
            "/insights/carolinas-infill-retail-resilience.html",
            "Idlewood Capital Insights · December 2026",
            "Why Sub-4% Vacancy Makes Carolinas Infill Retail Resilient",
            "Tight Charlotte MSA vacancy and firm national strip-center absorption set the backdrop for neighborhood retail.",
            body,
            related,
        ),
    )

    body = """
                <p>Grocery capital expenditure remains one of the clearest signals for neighborhood-center durability. On December 7, 2026, the Charlotte Business Journal reported that Harris Teeter announced roughly <strong>$253 million</strong> in Charlotte-area store modernization over three years, plus three new stores beginning in Clover, SC.</p>
                <p>On December 15, 2026, Shopping Center Business reported that Harris Teeter would add <strong>six new stores</strong> across the Southeast, on top of previously announced locations in Kannapolis, NC, Lake Wylie, SC, and Fort Mill, SC.</p>
                <p>In Concord, market activity remains visible: Christenbury Corners, a 120,689 SF Sprouts-anchored center that was 100% leased, sold on December 10, 2026 for $32.3M ($267/SF) according to Traded (reported December 15, 2026). Idlewood Capital and Morgan Company's South Union Shopping Center — a Food Lion-anchored center in Concord — was covered by Shopping Center Business on August 24, 2026.</p>
                <p>For neighborhood landlords, grocer investment reinforces why well-located community and strip retail continues to attract both operators and capital.</p>
                <h2 class="font-display text-2xl font-semibold text-gray-900 pt-4">Sources</h2>
                <ul class="list-disc pl-5 space-y-2 text-sm">
                    <li>Charlotte Business Journal — Dec 7, 2026: <a class="text-gold-600" href="https://www.bizjournals.com/charlotte/news/2026/12/07/harris-teeter-grocery-fuel-expansion-new-store.html" rel="noopener noreferrer" target="_blank">bizjournals.com</a></li>
                    <li>Shopping Center Business — Dec 15, 2026: <a class="text-gold-600" href="https://shoppingcenterbusiness.com/harris-teeter-to-add-six-new-stores-across-the-southeast/" rel="noopener noreferrer" target="_blank">shoppingcenterbusiness.com</a></li>
                    <li>Traded — Dec 15, 2026 (Christenbury Corners): <a class="text-gold-600" href="https://traded.co/deals/north-carolina/retail/sale/retail-sold-retail-at-7-christenbury-parkway-in-concord-for-32300000/" rel="noopener noreferrer" target="_blank">traded.co</a></li>
                    <li>Shopping Center Business — Aug 24, 2026 (South Union): <a class="text-gold-600" href="https://shoppingcenterbusiness.com/morgan-co-idlewood-capital-acquire-food-lion-anchored-center-in-concord-north-carolina-plan-redevelopment/" rel="noopener noreferrer" target="_blank">shoppingcenterbusiness.com</a></li>
                </ul>
"""
    related = """
            <div class="mt-10 border border-gray-200 p-5 text-sm space-y-2">
                <p class="font-semibold text-gray-900">Related portfolio</p>
                <a class="text-gold-600 block" href="../portfolio/south-union-shopping-center.html">South Union Shopping Center</a>
            </div>"""
    write(
        "insights/southeast-grocer-capex-tailwinds.html",
        article_shell(
            p,
            "Southeast Grocer Capex Tailwinds | Idlewood Insights",
            "What $250M+ in Southeast grocer capex means for neighborhood centers — sourced Dec 2026.",
            "/insights/southeast-grocer-capex-tailwinds.html",
            "Idlewood Capital Insights · December 2026",
            "Follow the Grocers: What $250M+ in Southeast Capex Means for Neighborhood Centers",
            "Harris Teeter modernization and new-store announcements point to continued investment behind neighborhood retail.",
            body,
            related,
        ),
    )

    body = """
                <p>Private capital continues to dominate Southeast multi-tenant retail transactions. Northmarq's Q3 2026 Multi-Tenant Retail Market Snapshot reported an average Southeast cap rate of <strong>6.92%</strong> (−10 bps quarter over quarter; −30 bps year over year). The Southeast captured <strong>26.1%</strong> of national volume.</p>
                <p>Most notably, <strong>private buyers accounted for 60%</strong> of acquisitions, compared with <strong>8%</strong> for REITs. That mix favors local operators who can move decisively on neighborhood, community, and strip retail — acquiring at a disciplined basis and creating value through repositioning, leasing, and hands-on asset management.</p>
                <h2 class="font-display text-2xl font-semibold text-gray-900 pt-4">Sources</h2>
                <ul class="list-disc pl-5 space-y-2 text-sm">
                    <li>Northmarq — Q3 2026 Multi-Tenant Retail Market Snapshot (checked 2026-12-11): <a class="text-gold-600" href="https://www.northmarq.com/insights/research/q3-2026-marketsnapshot-multi-tenant-retail" rel="noopener noreferrer" target="_blank">northmarq.com</a></li>
                </ul>
"""
    write(
        "insights/private-operator-edge-strip-retail.html",
        article_shell(
            p,
            "Private-Operator Edge in Strip Retail | Idlewood Insights",
            "Northmarq Q3 2026: private buyers were 60% of Southeast multi-tenant retail acquisitions.",
            "/insights/private-operator-edge-strip-retail.html",
            "Idlewood Capital Insights · December 2026",
            "The Private-Operator Edge in Southeast Strip Retail",
            "Why private buyers continue to set the pace in Southeast multi-tenant retail.",
            body,
            """<div class="mt-10 border border-gray-200 p-5 text-sm"><a class="text-gold-600" href="../strategy.html">Read our investment playbook →</a></div>""",
        ),
    )

    body = """
                <p>Adaptive reuse is a core Idlewood strategy: converting underutilized buildings into neighborhood retail that fits the surrounding community. In August 2026, Idlewood acquired 2025 North Davidson Street in Charlotte's NoDa neighborhood — a vacant single-story warehouse being repositioned into approximately 8,000 SF of multitenant retail near the LYNX Blue Line.</p>
                <p>The October 2026 press release describes a freestanding retail project with dedicated surface parking in a transit-oriented district. Delivery is targeted for the first quarter of 2027, with four renovated bays of roughly 2,000 SF each that can be combined.</p>
                <p>Projects like 2025 North Davidson illustrate how adaptive reuse can bring new retail life to established neighborhoods without waiting on ground-up entitlement cycles — complementary to broader Carolinas retail resilience reflected in sub-4% Charlotte MSA vacancy (Matthews, Q3 2026).</p>
                <h2 class="font-display text-2xl font-semibold text-gray-900 pt-4">Sources</h2>
                <ul class="list-disc pl-5 space-y-2 text-sm">
                    <li>Idlewood Capital — October 2026 press release: <a class="text-gold-600" href="../news/noda-north-davidson-retail.html">NoDa North Davidson retail</a></li>
                    <li>Matthews — Charlotte Retail Market Report Q3 2026: <a class="text-gold-600" href="https://www.matthews.com/insights/charlotte-retail-market-report-q3-2026" rel="noopener noreferrer" target="_blank">matthews.com</a></li>
                </ul>
"""
    write(
        "insights/adaptive-reuse-neighborhood-retail.html",
        article_shell(
            p,
            "Adaptive Reuse in Neighborhood Retail | Idlewood Insights",
            "How adaptive reuse turns underutilized buildings into neighborhood retail — NoDa case context.",
            "/insights/adaptive-reuse-neighborhood-retail.html",
            "Idlewood Capital Insights · December 2026",
            "Adaptive Reuse in Neighborhood Retail",
            "Giving an old warehouse a second life as multitenant retail in NoDa.",
            body,
            """<div class="mt-10 border border-gray-200 p-5 text-sm space-y-2"><a class="text-gold-600 block" href="../portfolio/2025-north-davidson.html">2025 North Davidson</a><a class="text-gold-600 block" href="../news/noda-north-davidson-retail.html">October 2026 press release</a></div>""",
        ),
    )


def upgrade_news_pages():
    p = "../"
    for name in ["south-union-acquisition.html", "noda-north-davidson-retail.html"]:
        path = ROOT / "news" / name
        original = path.read_text(encoding="utf-8")
        title_m = re.search(r"<title>(.*?)</title>", original)
        desc_m = re.search(r'<meta name="description" content="(.*?)"', original)
        title = title_m.group(1) if title_m else name
        desc = desc_m.group(1) if desc_m else ""
        main_m = re.search(r"<main[^>]*>(.*)</main>", original, re.S)
        if not main_m:
            print("skip no main", name)
            continue
        main_inner = main_m.group(1)
        # fix contact/portfolio anchors and legal links inside content if any
        main_inner = main_inner.replace("../index.html#contact", "../contact.html")
        main_inner = main_inner.replace("../index.html#portfolio", "../portfolio.html")
        main_inner = main_inner.replace('href="#"', 'href="../legal/privacy-policy.html"')  # too broad - undo
        # Better: only rewrite footer later; restore any accidental
        html = head(title, desc, f"/news/{name}", p)
        html += nav(p, "home")
        html += f"<main class=\"pt-32 pb-20\">{main_inner}</main>\n"
        html += footer(p)
        html += scripts_end(p)
        # Fix overly broad href="#" replacement — restore if we broke anchors
        html = html.replace('href="../legal/privacy-policy.html"', 'href="#"', 0)  # noop-ish
        path.write_text(html, encoding="utf-8")
        print("upgraded news", name)


def gen_news_hub_and_new():
    p = ""
    html = head("News | Idlewood Capital", "News and milestones from Idlewood Capital's Carolinas retail platform.", "/news.html", p)
    html += nav(p, "home")
    html += page_hero("News", "News &amp; Milestones", "Press releases and verified portfolio milestones.")
    cards = [
        ("news/noda-north-davidson-retail.html", "October 2026", "NoDa warehouse adaptive reuse", "assets/images/news/noda-davidson-rendering.webp"),
        ("news/south-union-acquisition.html", "August 2026", "South Union Shopping Center acquisition", "assets/images/news/south-union-1.jpg"),
        ("news/2710-gervais-redevelopment-complete.html", "2026", "2710 Gervais redevelopment complete", "assets/images/portfolio/2710-gervais.jpg"),
        ("news/2026-carolinas-retail-expansion.html", "2026", "2026 Carolinas retail expansion", "assets/images/portfolio/south-union.jpg"),
    ]
    grid = "".join(
        f'''<a href="{href}" class="block border border-gray-200 overflow-hidden hover:border-gold-500">
                <img src="{img}" alt="" class="h-44 w-full object-cover" loading="lazy">
                <div class="p-5"><p class="text-xs text-gray-500">{date}</p><h2 class="mt-2 font-display text-lg font-semibold">{title}</h2></div>
            </a>'''
        for href, date, title, img in cards
    )
    html += f'<section class="py-16 bg-white"><div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-2 gap-6">{grid}</div></section>'
    html += footer(p)
    html += scripts_end(p)
    write("news.html", html)

    # 2710 milestone
    body = """
                <p>Idlewood Capital has completed the redevelopment of 2710 Gervais Street in Columbia, South Carolina — Shoppes at Forest Hills — and the property is 100% leased.</p>
                <p>Acquired in January 2024 on the Gervais Street corridor, the center received a comprehensive 2025–2026 base-building renovation, including a new facade and storefronts, roof, outdoor patio, parking lot renovation, fire sprinkler system, and expanded building systems.</p>
                <p>The tenant lineup includes Salons by JC, Melrose Market, and JetSet Pilates (coming soon). The property comprises 15,430 SF GLA on approximately 1.20 acres.</p>
                <p><a class="text-gold-600 font-semibold" href="../portfolio/2710-gervais.html">View the property page →</a></p>
"""
    write(
        "news/2710-gervais-redevelopment-complete.html",
        article_shell(
            "../",
            "2710 Gervais Redevelopment Complete | Idlewood Capital",
            "2710 Gervais Street redevelopment is complete and 100% leased in Columbia, SC.",
            "/news/2710-gervais-redevelopment-complete.html",
            "Milestone · 2026",
            "2710 Gervais Redevelopment Complete and 100% Leased",
            "Neighborhood retail redevelopment on Columbia's Gervais Street corridor.",
            body,
        ).replace('nav(prefix, "insights"', 'nav(prefix, "home"'),  # already home via path check - insights path check uses /insights
    )

    body = """
                <p>During 2025–2026, Idlewood Capital expanded its Carolinas retail footprint with five acquisitions spanning Greater Charlotte and Concord:</p>
                <ul class="list-disc pl-5 space-y-2">
                    <li><strong>2025 North Davidson</strong> (Charlotte · NoDa) — acquired August 2026; adaptive reuse under renovation</li>
                    <li><strong>South Union Shopping Center</strong> (Concord) — acquired July 2026 in a joint venture with Morgan Company; Food Lion-anchored redevelopment</li>
                    <li><strong>Lawyer's Square</strong> (Mint Hill) — acquired February 2026; anchored center, 100% occupied</li>
                    <li><strong>8910 South Tryon</strong> (Charlotte · Steele Creek) — acquired February 2026; fully leased neighborhood strip</li>
                    <li><strong>Derita Plaza</strong> (Charlotte · Derita) — assembled January and July 2025; active lease-up</li>
                </ul>
                <p>Together with legacy Carolinas assets, Idlewood's active portfolio stands at 10 properties. Explore the full portfolio for property-level details.</p>
                <p><a class="text-gold-600 font-semibold" href="../portfolio.html">Open the Portfolio Explorer →</a></p>
"""
    write(
        "news/2026-carolinas-retail-expansion.html",
        article_shell(
            "../",
            "2026 Carolinas Retail Expansion | Idlewood Capital",
            "Idlewood Capital's 2025–2026 Carolinas retail acquisitions across Charlotte, Concord, and Mint Hill.",
            "/news/2026-carolinas-retail-expansion.html",
            "Milestone · 2026",
            "2026 Carolinas Retail Expansion",
            "Five retail acquisitions deepen Idlewood's Carolinas footprint.",
            body,
        ),
    )


def gen_legal_seo():
    p = "../"
    privacy = head(
        "Privacy Policy | Idlewood Capital",
        "Privacy Policy for idlewoodcapital.com — draft for counsel review.",
        "/legal/privacy-policy.html",
        p,
    )
    privacy += nav(p, "")
    privacy += f"""
    <main class="pt-32 pb-20">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 prose-idlewood text-gray-700 space-y-5 text-sm leading-relaxed">
            <p class="text-xs font-semibold uppercase tracking-wider text-amber-700 bg-amber-50 inline-block px-2 py-1">DRAFT — [TO CONFIRM] with George / counsel before publishing</p>
            <h1 class="font-display text-3xl font-bold text-gray-900">Privacy Policy</h1>
            <p>Effective date: [TO CONFIRM]</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Who we are</h2>
            <p>This website is operated by [TO CONFIRM: Idlewood Capital, LLC]. Mailing address: [TO CONFIRM — 211 East Blvd., Charlotte, NC 28203]. Privacy contact: [TO CONFIRM — info@idlewoodcapital.com].</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Information we collect</h2>
            <p>(a) Details you submit via forms (name, email, phone, inquiry type, message, and any optional fields you provide). (b) Basic technical and log data such as IP address, browser type, and pages viewed, and cookies/analytics associated with hosting. This site uses Vercel Analytics and Speed Insights scripts on pages where present.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">How we use information</h2>
            <p>We use information to answer inquiries, operate and secure the site, and comply with law. <strong>We do not sell your personal information.</strong></p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Sharing</h2>
            <p>We share information only with service providers that help run the site, forms, and email (for example hosting and email delivery) and as required by law.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Retention &amp; security</h2>
            <p>We keep information as long as needed to respond to inquiries and meet legal obligations. We use reasonable safeguards, but no method of transmission over the internet is completely secure.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Your choices</h2>
            <p>To request access, correction, or deletion, contact [TO CONFIRM: info@idlewoodcapital.com].</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Children &amp; third-party links</h2>
            <p>This site is not directed to children under 13. We are not responsible for external sites linked from these pages (including LinkedIn or any investor portal).</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Updates</h2>
            <p>We may update this policy from time to time. The effective date above will change when updates are posted.</p>
        </div>
    </main>
"""
    privacy += footer(p)
    privacy += scripts_end(p)
    write("legal/privacy-policy.html", privacy)

    terms = head(
        "Terms of Use | Idlewood Capital",
        "Terms of Use for idlewoodcapital.com — draft for counsel review.",
        "/legal/terms-of-use.html",
        p,
    )
    terms += nav(p, "")
    terms += f"""
    <main class="pt-32 pb-20">
        <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 text-gray-700 space-y-5 text-sm leading-relaxed">
            <p class="text-xs font-semibold uppercase tracking-wider text-amber-700 bg-amber-50 inline-block px-2 py-1">DRAFT — [TO CONFIRM] with George / counsel before publishing</p>
            <h1 class="font-display text-3xl font-bold text-gray-900">Terms of Use</h1>
            <p>Effective date: [TO CONFIRM]</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Informational only</h2>
            <p>{DISCLAIMER} Browsing this website or submitting a form does not create an advisory, fiduciary, or client relationship.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Intellectual property</h2>
            <p>Idlewood owns the site copy, design, and marks unless otherwise noted. Confirm rights and licenses to all photos and graphics before relying on them publicly.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Acceptable use</h2>
            <p>You may not scrape, harvest, frame, or attempt to breach the site or any portal.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">No warranties</h2>
            <p>Information is provided "as is" and "as available" without warranty of accuracy or completeness and without a duty to update.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Third-party links</h2>
            <p>Links are provided for convenience only and do not constitute endorsement.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Limitation of liability</h2>
            <p>To the fullest extent permitted by law, Idlewood is not liable for damages arising from use of the site.</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Governing law</h2>
            <p>[TO CONFIRM: North Carolina] law; venue in [TO CONFIRM: Mecklenburg County, North Carolina].</p>
            <h2 class="font-display text-xl font-semibold text-gray-900 pt-4">Contact</h2>
            <p>[TO CONFIRM: info@idlewoodcapital.com] · 211 East Blvd., Charlotte, NC 28203</p>
        </div>
    </main>
"""
    terms += footer(p)
    terms += scripts_end(p)
    write("legal/terms-of-use.html", terms)

    # 404
    p0 = ""
    n404 = head("Page Not Found | Idlewood Capital", "The page you requested could not be found.", "/404.html", p0)
    n404 += nav(p0, "")
    n404 += """
    <main class="pt-32 pb-24">
        <div class="max-w-xl mx-auto px-4 text-center">
            <p class="text-gold-600 font-semibold tracking-wider uppercase text-sm">404</p>
            <h1 class="mt-3 font-display text-4xl font-bold text-gray-900">Page not found</h1>
            <p class="mt-4 text-gray-600">The page you requested is unavailable or may have moved.</p>
            <div class="mt-8 flex flex-wrap justify-center gap-4">
                <a href="index.html" class="px-5 py-2.5 bg-gray-900 text-white font-semibold">Home</a>
                <a href="portfolio.html" class="px-5 py-2.5 border border-gray-300 font-semibold">Portfolio</a>
                <a href="news.html" class="px-5 py-2.5 border border-gray-300 font-semibold">News</a>
                <a href="contact.html" class="px-5 py-2.5 border border-gray-300 font-semibold">Contact</a>
            </div>
        </div>
    </main>
"""
    n404 += footer(p0)
    n404 += scripts_end(p0)
    write("404.html", n404)

    pages = [
        "",
        "portfolio.html",
        "strategy.html",
        "investors.html",
        "investor-portal.html",
        "acquisitions.html",
        "acquisitions-criteria.html",
        "leasing.html",
        "markets.html",
        "insights.html",
        "insights/carolinas-infill-retail-resilience.html",
        "insights/southeast-grocer-capex-tailwinds.html",
        "insights/private-operator-edge-strip-retail.html",
        "insights/adaptive-reuse-neighborhood-retail.html",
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
    ]
    urls = []
    for pg in pages:
        loc = "https://www.idlewoodcapital.com/" + (pg if pg else "")
        if pg == "":
            loc = "https://www.idlewoodcapital.com/"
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

Disallow: /investor-updates/
Disallow: /backup/

Sitemap: https://www.idlewoodcapital.com/sitemap.xml
""",
    )

    # login-failed light touch
    lf = ROOT / "login-failed.html"
    if lf.exists():
        text = lf.read_text(encoding="utf-8")
        if 'name="robots"' not in text:
            text = text.replace(
                "<head>",
                '<head>\n    <meta name="robots" content="noindex, nofollow">',
                1,
            )
        if "investor-portal.html" not in text or "request" not in text.lower():
            # add a simple link near CTA if possible
            text = text.replace(
                "invitation only",
                'invitation only. <a href="investor-portal.html">Request portal access or send an inquiry</a>',
                1,
            )
        text = text.replace("© 2025", "© 2026")
        text = text.replace("&copy; 2025", "&copy; 2026")
        lf.write_text(text, encoding="utf-8")
        print("updated login-failed.html")


def fix_news_upgrade():
    """Re-upgrade news pages carefully without breaking # anchors in article."""
    p = "../"
    for name in ["south-union-acquisition.html", "noda-north-davidson-retail.html"]:
        path = ROOT / "news" / name
        original = path.read_text(encoding="utf-8")
        # If already upgraded with site-nav, extract main again from current
        title_m = re.search(r"<title>(.*?)</title>", original)
        desc_m = re.search(r'<meta name="description" content="(.*?)"', original)
        title = title_m.group(1) if title_m else name
        desc = desc_m.group(1) if desc_m else ""
        main_m = re.search(r"<main[^>]*>(.*)</main>", original, re.S)
        if not main_m:
            continue
        main_inner = main_m.group(1)
        main_inner = main_inner.replace("../index.html#contact", "../contact.html")
        main_inner = main_inner.replace("../index.html#portfolio", "../portfolio.html")
        # Fix privacy/terms in old footers inside main if any - unlikely
        html = head(title, desc, f"/news/{name}", p)
        html += nav(p, "home")
        html += f"    <main class=\"pt-32 pb-20\">{main_inner}\n    </main>\n"
        html += footer(p)
        html += scripts_end(p)
        path.write_text(html, encoding="utf-8")
        print("fixed news", name)


if __name__ == "__main__":
    gen_insights_hub()
    gen_insight_articles()
    fix_news_upgrade()
    gen_news_hub_and_new()
    gen_legal_seo()
    print("insights/news/legal done")
