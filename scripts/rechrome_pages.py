#!/usr/bin/env python3
"""Replace nav+footer on every HTML page with updated shared chrome."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_expansion import nav, footer, scripts_end

ROOT = Path(__file__).resolve().parents[1]

ACTIVE = {
    "index.html": "home",
    "portfolio.html": "portfolio",
    "strategy.html": "strategy",
    "investors.html": "investors",
    "investor-portal.html": "investors",
    "acquisitions.html": "acquisitions",
    "about.html": "about",
    "contact.html": "contact",
    "leasing.html": "home",
    "news.html": "home",
    "404.html": "",
    "login-failed.html": "investors",
}


def depth_prefix(rel: Path) -> str:
    depth = len(rel.parts) - 1
    return "" if depth == 0 else "../" * depth


def active_for(rel: Path) -> str:
    s = str(rel).replace("\\", "/")
    if s.startswith("portfolio/"):
        return "portfolio"
    if s.startswith("news/"):
        return "home"
    if s.startswith("legal/"):
        return ""
    return ACTIVE.get(s, "")


def replace_chrome(html: str, prefix: str, active: str, extras: list[str] | None = None) -> str:
    # Replace from <body...> through end of </nav>
    new_nav = nav(prefix, active)
    # nav() returns body+nav; strip leading <body...> from replacement if body already exists
    nav_only = re.sub(r"^<body[^>]*>\s*", "", new_nav, count=1)

    html = re.sub(r"<body[^>]*>\s*", f'<body class="bg-white text-gray-900 font-sans">\n', html, count=1)
    html = re.sub(
        r"<nav class=\"site-nav[\s\S]*?</nav>",
        nav_only.strip(),
        html,
        count=1,
    )

    # Replace footer block
    new_footer = footer(prefix)
    # footer includes script site.js — strip trailing script from footer helper for now
    footer_html = re.sub(r'\s*<script defer src="[^"]*assets/js/site\.js"></script>\s*$', "", new_footer)

    html = re.sub(r"<footer class=\"bg-gray-900[\s\S]*?</footer>", footer_html.strip(), html, count=1)

    # Ensure site.js present once before </body>
    # Remove existing site.js and known module scripts then re-add
    # Keep page-specific scripts that aren't our modules
    return html


def main():
    for path in sorted(ROOT.rglob("*.html")):
        if any(x in path.parts for x in [".git", "backup", "partials"]):
            continue
        rel = path.relative_to(ROOT)
        prefix = depth_prefix(rel)
        active = active_for(rel)
        html = path.read_text(encoding="utf-8")
        if 'class="site-nav' not in html and "<nav " not in html:
            print("skip (no nav)", rel)
            continue
        html2 = replace_chrome(html, prefix, active)
        # Strip dead links to deleted pages anywhere in page
        html2 = html2.replace(f"{prefix}markets.html", f"{prefix}strategy.html")
        html2 = re.sub(rf'href="{re.escape(prefix)}insights\.html"', f'href="{prefix}news.html"', html2)
        html2 = re.sub(rf'href="{re.escape(prefix)}insights/[^"]+"', f'href="{prefix}news.html"', html2)
        html2 = html2.replace(f"{prefix}acquisitions-criteria.html", f"{prefix}acquisitions.html")
        # Remove nav links that may remain if regex failed partially — cleanup leftover leasing/markets/insights in header only is handled by nav replace
        path.write_text(html2, encoding="utf-8")
        print("rechromed", rel)


if __name__ == "__main__":
    main()
