#!/usr/bin/env python3
"""Generate 1-page Idlewood Capital Broker Buy Box PDF (US Letter)."""
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "docs" / "idlewood-capital-acquisition-criteria.pdf"

NAVY = HexColor("#111827")
GOLD = HexColor("#c5a572")
GOLD_DK = HexColor("#a17d42")
GRAY = HexColor("#4b5563")
LIGHT = HexColor("#f8fafc")
RULE = HexColor("#e5e7eb")


def draw():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=letter)
    w, h = letter
    margin = 0.65 * inch

    # Header bar
    c.setFillColor(NAVY)
    c.rect(0, h - 1.15 * inch, w, 1.15 * inch, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, h - 1.20 * inch, w, 0.05 * inch, fill=1, stroke=0)

    c.setFillColor(white)
    c.setFont("Times-Bold", 22)
    c.drawString(margin, h - 0.55 * inch, "IDLEWOOD CAPITAL")
    c.setFont("Helvetica", 10)
    c.setFillColor(GOLD)
    c.drawString(margin, h - 0.78 * inch, "ACQUISITION CRITERIA  ·  BROKER BUY BOX")
    c.setFillColor(HexColor("#d1d5db"))
    c.setFont("Helvetica", 8)
    c.drawRightString(w - margin, h - 0.55 * inch, "Charlotte, NC")
    c.drawRightString(w - margin, h - 0.72 * inch, "www.idlewoodcapital.com")

    y = h - 1.55 * inch
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 14)
    c.drawString(margin, y, "What We Buy")
    y -= 0.18 * inch
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.line(margin, y, margin + 1.4 * inch, y)
    y -= 0.28 * inch

    rows = [
        ("Property Type", "Multi-tenant neighborhood, community, and strip retail centers"),
        ("Size", "10,000+ SF"),
        ("Price", "Up to $30,000,000"),
        ("Strategy", "Value-Add, Redevelopment, and Core-Plus"),
        ("Core Geography", "North Carolina, South Carolina, Virginia, Georgia, and Tennessee"),
        ("Broader Sunbelt", "Florida and Texas"),
        ("Exclusions", "Malls, typical single-tenant net lease, standalone office, industrial, and multifamily"),
    ]

    c.setFillColor(LIGHT)
    c.roundRect(margin - 0.08 * inch, y - 2.55 * inch, w - 2 * margin + 0.16 * inch, 2.7 * inch, 6, fill=1, stroke=0)

    row_y = y - 0.05 * inch
    for label, value in rows:
        c.setFillColor(GOLD_DK)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(margin + 0.12 * inch, row_y, label.upper())
        c.setFillColor(NAVY)
        c.setFont("Helvetica", 10)
        c.drawString(margin + 1.55 * inch, row_y, value)
        row_y -= 0.34 * inch
        c.setStrokeColor(RULE)
        c.setLineWidth(0.5)
        c.line(margin + 0.12 * inch, row_y + 0.18 * inch, w - margin - 0.12 * inch, row_y + 0.18 * inch)

    y = row_y - 0.15 * inch
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 14)
    c.drawString(margin, y, "How We Work With Brokers & Sellers")
    y -= 0.18 * inch
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.line(margin, y, margin + 2.6 * inch, y)
    y -= 0.32 * inch

    steps = [
        ("1", "Share the Opportunity", "Send a brief package or submit via idlewoodcapital.com/acquisitions.html"),
        ("2", "Principal Review", "Direct review by Idlewood principals — no investment-committee layers"),
        ("3", "Clear Next Steps", "We follow up with interest, clarifying questions, or a polite pass"),
    ]
    box_w = (w - 2 * margin - 0.3 * inch) / 3
    for i, (num, title, blurb) in enumerate(steps):
        x = margin + i * (box_w + 0.15 * inch)
        c.setFillColor(NAVY)
        c.circle(x + 0.18 * inch, y + 0.05 * inch, 0.16 * inch, fill=1, stroke=0)
        c.setFillColor(GOLD)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(x + 0.18 * inch, y - 0.02 * inch, num)
        c.setFillColor(NAVY)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(x + 0.42 * inch, y, title)
        c.setFillColor(GRAY)
        c.setFont("Helvetica", 8)
        text = c.beginText(x, y - 0.22 * inch)
        text.setLeading(10)
        for line in _wrap(blurb, 32):
            text.textLine(line)
        c.drawText(text)

    y -= 1.05 * inch
    c.setFillColor(NAVY)
    c.roundRect(margin, y - 0.85 * inch, w - 2 * margin, 0.95 * inch, 6, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(margin + 0.25 * inch, y - 0.22 * inch, "SUBMIT OFF-MARKET AND ON-MARKET OPPORTUNITIES")
    c.setFillColor(white)
    c.setFont("Helvetica", 10)
    c.drawString(margin + 0.25 * inch, y - 0.45 * inch, "info@idlewoodcapital.com  ·  211 East Blvd., Charlotte, NC 28203")
    c.drawString(margin + 0.25 * inch, y - 0.65 * inch, "www.idlewoodcapital.com/acquisitions.html  ·  Direct principal review")

    # Footer disclaimer
    c.setFillColor(GRAY)
    c.setFont("Helvetica", 7)
    disc = (
        "For informational purposes only. Nothing herein is an offer to sell, or a solicitation of an offer to buy, "
        "any security, investment, or interest in any property. © Idlewood Capital."
    )
    c.drawString(margin, 0.45 * inch, disc)

    c.showPage()
    c.save()


def _wrap(text: str, width: int):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if len(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


if __name__ == "__main__":
    draw()
    reader = PdfReader(str(OUT))
    pages = len(reader.pages)
    size = OUT.stat().st_size
    print(f"wrote {OUT} pages={pages} bytes={size}")
    assert pages == 1, pages
    assert size > 1000, size
