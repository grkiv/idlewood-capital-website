#!/usr/bin/env python3
"""Generate shared shells and multi-page expansion content for Idlewood Capital preview."""
from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.idlewoodcapital.com"

PORTFOLIO_ORDER = [
    "2025-north-davidson",
    "south-union-shopping-center",
    "lawyers-square",
    "8910-south-tryon",
    "derita-plaza",
    "2710-gervais",
    "noda-tryon-land",
    "monroe-road",
    "city-green",
    "central-ave",
    "2422-sugar-creek",
]

PORTFOLIO_META = {
    "2025-north-davidson": {
        "name": "2025 North Davidson",
        "market": "Charlotte",
        "submarket": "NoDa",
        "related": ["noda-tryon-land"],
    },
    "south-union-shopping-center": {
        "name": "South Union Shopping Center",
        "market": "Concord",
        "submarket": "Concord",
        "related": [],
    },
    "lawyers-square": {
        "name": "Lawyer's Square",
        "market": "Mint Hill",
        "submarket": "Mint Hill",
        "related": [],
    },
    "8910-south-tryon": {
        "name": "8910 South Tryon",
        "market": "Charlotte",
        "submarket": "Steele Creek",
        "related": [],
    },
    "derita-plaza": {
        "name": "Derita Plaza",
        "market": "Charlotte",
        "submarket": "Derita",
        "related": ["2422-sugar-creek"],
    },
    "2710-gervais": {
        "name": "2710 Gervais Street",
        "market": "Columbia, SC",
        "submarket": "Gervais Street",
        "related": [],
    },
    "noda-tryon-land": {
        "name": "NoDa Tryon Land",
        "market": "Charlotte",
        "submarket": "NoDa",
        "related": ["2025-north-davidson"],
    },
    "monroe-road": {
        "name": "Monroe Road",
        "market": "Charlotte",
        "submarket": "Oakhurst",
        "related": [],
    },
    "city-green": {
        "name": "City Green",
        "market": "Charlotte",
        "submarket": "Uptown",
        "related": [],
    },
    "central-ave": {
        "name": "Central Avenue",
        "market": "Charlotte",
        "submarket": "Plaza Midwood",
        "related": [],
    },
    "2422-sugar-creek": {
        "name": "2422 W Sugar Creek",
        "market": "Charlotte",
        "submarket": "Derita",
        "related": ["derita-plaza"],
    },
}

DISCLAIMER = (
    'For informational purposes only. Nothing on this website is an offer to sell, '
    'or a solicitation of an offer to buy, any security, investment, or interest in any '
    'property, nor is it investment, legal, or tax advice. Past performance does not '
    'guarantee future results.'
)

FORM_DISCLAIMER = (
    "Submitting this form is for general inquiry only and does not create an advisory, "
    "fiduciary, or investor relationship, or constitute an offer or commitment to invest."
)

KORNEGAY_ATTR = (
    "Track record includes investments made by George Kornegay through Kornegay Capital "
    "(2016–2024), prior to Idlewood's formation."
)


def depth_prefix(rel_path: str) -> str:
    depth = rel_path.count("/")
    return "" if depth == 0 else "../" * depth


def head(
    title: str,
    description: str,
    canonical_path: str,
    prefix: str,
    og_image: str | None = None,
    extra: str = "",
    noindex: bool = False,
) -> str:
    og = og_image or f"{prefix}assets/images/logo.svg"
    robots = '<meta name="robots" content="noindex, nofollow">\n    ' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    {robots}<link rel="canonical" href="{SITE}{canonical_path}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{SITE}{canonical_path}">
    <meta property="og:image" content="{SITE}/{og.lstrip('./').replace(prefix, '') if not og.startswith('http') else og}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <link rel="icon" type="image/svg+xml" href="{prefix}assets/images/favicon.svg">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    colors: {{
                        gold: {{ 500: '#c5a572', 600: '#b8935a', 700: '#a17d42' }}
                    }},
                    fontFamily: {{
                        'display': ['Playfair Display', 'serif'],
                        'sans': ['Inter', 'system-ui', 'sans-serif']
                    }}
                }}
            }}
        }}
    </script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="{prefix}assets/css/site.css">
    <script>
        window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
    </script>
    <script defer src="/_vercel/insights/script.js"></script>
    <script defer src="/_vercel/speed-insights/script.js"></script>
    {extra}
</head>
"""


def nav(prefix: str, active: str = "") -> str:
    def link(key: str, href: str, label: str) -> str:
        cls = "text-gold-500 font-medium" if active == key else "text-gray-700 hover:text-gold-500 font-medium transition-colors"
        return f'<a href="{prefix}{href}" class="{cls}">{label}</a>'

    links = [
        ("portfolio", "portfolio.html", "Portfolio"),
        ("strategy", "strategy.html", "Strategy"),
        ("investors", "investors.html", "Investors"),
        ("acquisitions", "acquisitions.html", "Acquisitions"),
        ("leasing", "leasing.html", "Leasing"),
        ("markets", "markets.html", "Markets"),
        ("insights", "insights.html", "Insights"),
        ("about", "about.html", "About"),
        ("contact", "contact.html", "Contact"),
    ]
    desktop = "\n                    ".join(link(*x) for x in links)
    mobile = "\n                    ".join(link(*x) for x in links)
    return f"""<body class="bg-white text-gray-900 font-sans">
    <nav class="site-nav fixed top-0 left-0 right-0 bg-white/95 backdrop-blur-lg border-b border-gray-200 z-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between items-center h-20">
                <div class="flex items-center min-w-0">
                    <a href="{prefix}index.html" class="flex items-center space-x-3">
                        <img src="{prefix}assets/images/logo.svg" alt="Idlewood Capital" class="h-10 w-auto sm:h-12">
                        <div class="flex flex-col">
                            <span class="font-display text-lg sm:text-xl font-bold text-gray-900">IDLEWOOD</span>
                            <span class="text-[10px] sm:text-xs font-semibold tracking-wider text-gold-500">CAPITAL</span>
                        </div>
                    </a>
                </div>
                <div class="hidden xl:flex items-center gap-5 text-sm">
                    {desktop}
                    <a href="{prefix}investor-portal.html" class="ml-1 px-3 py-1.5 text-xs font-semibold rounded-full border border-gold-500/40 text-gold-700 hover:bg-gold-500/10 transition-colors">Investor Portal</a>
                </div>
                <button id="mobile-menu-button" class="xl:hidden p-2" aria-label="Toggle menu" aria-expanded="false">
                    <svg class="h-6 w-6 text-gray-700" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
                    </svg>
                </button>
            </div>
            <div id="mobile-menu" class="hidden xl:hidden pb-4">
                <div class="flex flex-col space-y-3 text-sm">
                    {mobile}
                    <a href="{prefix}investor-portal.html" class="mt-2 px-4 py-2 text-center text-sm font-semibold rounded-full border border-gold-500/40 text-gold-700">Investor Portal</a>
                </div>
            </div>
        </div>
    </nav>
"""


def footer(prefix: str) -> str:
    return f"""
    <footer class="bg-gray-900 text-white pt-16 pb-10">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
                <div>
                    <p class="font-display text-lg font-semibold mb-4">Explore</p>
                    <ul class="space-y-2 text-sm text-gray-300">
                        <li><a class="hover:text-gold-500" href="{prefix}portfolio.html">Portfolio</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}strategy.html">Strategy</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}markets.html">Markets</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}insights.html">Insights</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}news.html">News</a></li>
                    </ul>
                </div>
                <div>
                    <p class="font-display text-lg font-semibold mb-4">Partner With Us</p>
                    <ul class="space-y-2 text-sm text-gray-300">
                        <li><a class="hover:text-gold-500" href="{prefix}investors.html">Equity Investors</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}acquisitions.html">Brokers &amp; Sellers</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}leasing.html">Retail Tenants</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}investor-portal.html">Investor Portal</a></li>
                    </ul>
                </div>
                <div>
                    <p class="font-display text-lg font-semibold mb-4">Company</p>
                    <ul class="space-y-2 text-sm text-gray-300">
                        <li><a class="hover:text-gold-500" href="{prefix}about.html">About</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}contact.html">Contact</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}legal/privacy-policy.html">Privacy Policy</a></li>
                        <li><a class="hover:text-gold-500" href="{prefix}legal/terms-of-use.html">Terms of Use</a></li>
                    </ul>
                </div>
                <div>
                    <p class="font-display text-lg font-semibold mb-4">Contact</p>
                    <p class="text-sm text-gray-300 leading-relaxed">211 East Blvd.<br>Charlotte, NC 28203</p>
                    <p class="mt-3 text-sm"><a class="text-gold-500 hover:text-gold-600" href="mailto:info@idlewoodcapital.com">info@idlewoodcapital.com</a></p>
                    <p class="mt-3 text-sm"><a class="text-gray-300 hover:text-gold-500" href="https://www.linkedin.com/company/idlewood-capital" rel="noopener noreferrer" target="_blank">LinkedIn</a></p>
                </div>
            </div>
            <div class="border-t border-gray-800 pt-8 space-y-4">
                <p class="text-xs text-gray-400 leading-relaxed max-w-5xl">{DISCLAIMER}</p>
                <p class="text-sm text-gray-500">&copy; <span data-year>2026</span> [TO CONFIRM: Idlewood Capital, LLC]. All rights reserved.</p>
            </div>
        </div>
    </footer>
    <script defer src="{prefix}assets/js/site.js"></script>
"""


def scripts_end(prefix: str, extras: list[str] | None = None) -> str:
    bits = []
    for e in extras or []:
        bits.append(f'    <script defer src="{prefix}assets/js/{e}"></script>')
    return "\n".join(bits) + "\n</body>\n</html>\n"


def form_fields(inquiry: str, extra_html: str = "", message_rows: int = 5) -> str:
    return f"""
                <input type="hidden" name="inquiryType" value="{inquiry}">
                <div class="hp-field" aria-hidden="true">
                    <label>Company website<input type="text" name="company_website" tabindex="-1" autocomplete="off"></label>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1" for="name">Name *</label>
                        <input id="name" name="name" required class="w-full border border-gray-300 px-3 py-2 focus:border-gold-500 focus:ring-1 focus:ring-gold-500" type="text">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1" for="email">Email *</label>
                        <input id="email" name="email" required class="w-full border border-gray-300 px-3 py-2 focus:border-gold-500 focus:ring-1 focus:ring-gold-500" type="email">
                    </div>
                </div>
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1" for="phone">Phone</label>
                    <input id="phone" name="phone" class="w-full border border-gray-300 px-3 py-2 focus:border-gold-500 focus:ring-1 focus:ring-gold-500" type="tel">
                </div>
                {extra_html}
                <div class="mt-4">
                    <label class="block text-sm font-medium text-gray-700 mb-1" for="message">Message *</label>
                    <textarea id="message" name="message" required rows="{message_rows}" class="w-full border border-gray-300 px-3 py-2 focus:border-gold-500 focus:ring-1 focus:ring-gold-500"></textarea>
                </div>
                <p class="mt-4 text-xs text-gray-500 leading-relaxed">{FORM_DISCLAIMER}</p>
                <button type="submit" class="mt-5 inline-flex items-center px-6 py-3 bg-gradient-to-r from-gold-500 to-gold-600 text-white font-semibold hover:from-gold-600 hover:to-gold-700 transition-all">Submit</button>
                <p data-form-status class="mt-4 text-sm" role="status"></p>
"""


def page_hero(eyebrow: str, title: str, sub: str) -> str:
    return f"""
    <section class="page-hero pt-32 pb-16 text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8" data-reveal>
            <p class="text-gold-500 text-sm font-semibold tracking-wider uppercase mb-3">{eyebrow}</p>
            <h1 class="font-display text-3xl sm:text-4xl md:text-5xl font-bold max-w-4xl">{title}</h1>
            <p class="mt-5 text-lg text-gray-300 max-w-3xl">{sub}</p>
        </div>
    </section>
"""


def write(path: str, content: str) -> None:
    full = ROOT / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding="utf-8")
    print(f"wrote {path}")


def carolinas_map_svg(attrs: str = 'data-carolinas-map class="w-full h-auto"') -> str:
    # Simplified Carolinas silhouette in viewBox 0 0 100 100
    return f"""
<svg viewBox="0 0 100 100" {attrs} role="img" aria-label="Carolinas portfolio footprint map">
  <rect width="100" height="100" fill="#f8fafc"/>
  <path fill="#e5e7eb" stroke="#9ca3af" stroke-width="0.4" d="M18,28 C28,18 48,16 62,22 C70,20 78,24 82,32 L86,48 C80,52 74,58 70,68 C62,78 52,84 40,82 C28,80 20,70 16,58 C12,46 12,36 18,28 Z"/>
  <path fill="#d1d5db" stroke="#9ca3af" stroke-width="0.35" d="M40,70 C52,72 62,68 70,60 C76,70 72,82 60,88 C48,92 36,86 34,76 C36,74 38,72 40,70 Z"/>
  <text x="36" y="48" fill="#6b7280" font-size="3.5" font-family="Inter,sans-serif">NC</text>
  <text x="52" y="80" fill="#6b7280" font-size="3.5" font-family="Inter,sans-serif">SC</text>
  <text x="8" y="96" fill="#9ca3af" font-size="2.8" font-family="Inter,sans-serif">Illustrative footprint — markers approximate</text>
</svg>
"""


def southeast_map_svg() -> str:
    return """
<svg viewBox="0 0 640 360" class="w-full h-auto" role="img" aria-label="Southeast and Sunbelt target states map">
  <rect width="640" height="360" fill="#f8fafc"/>
  <!-- Core Southeast -->
  <g fill="#c5a572" fill-opacity="0.35" stroke="#a17d42" stroke-width="1.5">
    <path d="M420,40 L500,50 L510,120 L470,150 L400,140 Z"><title>Virginia</title></path>
    <path d="M380,120 L470,150 L460,210 L390,200 Z"><title>North Carolina</title></path>
    <path d="M390,200 L460,210 L440,270 L370,250 Z"><title>South Carolina</title></path>
    <path d="M320,180 L390,200 L370,250 L300,240 Z"><title>Georgia</title></path>
    <path d="M300,140 L380,120 L390,200 L320,180 Z"><title>Tennessee</title></path>
  </g>
  <!-- Broader Sunbelt -->
  <g fill="#c5a572" fill-opacity="0.12" stroke="#b8935a" stroke-width="1" stroke-dasharray="4 3">
    <path d="M300,240 L370,250 L390,320 L300,310 Z"><title>Florida</title></path>
    <path d="M80,180 L220,170 L230,280 L70,290 Z"><title>Texas</title></path>
  </g>
  <circle cx="400" cy="165" r="7" fill="#111827"/>
  <circle cx="400" cy="165" r="3" fill="#c5a572"/>
  <text x="412" y="168" font-size="12" font-family="Inter,sans-serif" fill="#111827" font-weight="600">Charlotte HQ</text>
  <text x="24" y="36" font-size="14" font-family="Playfair Display,serif" fill="#111827" font-weight="600">Target Geography</text>
  <text x="24" y="56" font-size="11" font-family="Inter,sans-serif" fill="#6b7280">Core: NC, SC, VA, GA, TN · Broader Sunbelt: FL, TX</text>
</svg>
"""


if __name__ == "__main__":
    print("Template helpers loaded. Import from sibling generators.")
