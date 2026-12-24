"""Build docs/sales/site-booking-care-one-pager.pdf.

Change the prices below, then run from anywhere:

    pip install reportlab
    python scripts/make-care-one-pager.py

Keep the wording in step with care/index.html and docs/sales/site-booking-care-copy.md.
"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import HRFlowable, Image, Paragraph, SimpleDocTemplate, Spacer, Table

PRICE_YEAR = "$1,200"
PRICE_MONTH = "$100"

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "images" / "primary-logo.png"
OUTPUT = ROOT / "docs" / "sales" / "site-booking-care-one-pager.pdf"

NAVY = HexColor("#001a4d")
ORANGE = HexColor("#ff5910")
SLATE = HexColor("#4a5670")
RULE = HexColor("#d5d9e2")
PANEL = HexColor("#f7f4ef")

MARGIN = 45.6
WIDTH = letter[0] - 2 * MARGIN

INCLUDED = [
    "Domain renewal",
    "Website hosting and SSL",
    "Custom booking system hosting and uptime monitoring",
    "Security and maintenance for the booking stack",
    "Support for booking and calendar issues",
    "Small tweaks (hours, services, copy fixes) up to 45 minutes per month "
    "(unused time does not roll over)",
]
NOT_INCLUDED = [
    "Redesigns or new page builds",
    "New features beyond the live booking flow",
    "Content overhauls or photography",
    "Ads or social media management",
    "Third-party SaaS fees outside hosting and domain",
]


def text(content, size, color=SLATE, bold=False, leading=None, after=0, **extra):
    """Return one styled paragraph."""
    style = ParagraphStyle(
        "text",
        fontName="Helvetica-Bold" if bold else "Helvetica",
        fontSize=size,
        leading=leading or size * 1.4,
        textColor=color,
        spaceAfter=after,
        **extra,
    )
    return Paragraph(content, style)


def label(content):
    return text(content, 8, ORANGE, bold=True, after=4)


def bullets(items, color):
    return [text(item, 9, color, leading=13.5, leftIndent=9, bulletText="•") for item in items]


def panel(cells):
    """Return a full-width row of bordered boxes, one per cell."""
    return Table(
        [cells],
        colWidths=[WIDTH / len(cells)] * len(cells),
        style=[
            ("BACKGROUND", (0, 0), (-1, -1), PANEL),
            ("GRID", (0, 0), (-1, -1), 0.75, RULE),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ],
    )


def link(path):
    return f'<a href="https://calvindaniel.com/{path}/">calvindaniel.com/{path}/</a>'


def build():
    logo = Image(str(LOGO), width=145, height=145 * 232 / 1200)
    story = [
        logo,
        Spacer(1, 10),
        text("ONGOING", 8, ORANGE, after=4),
        text("Site &amp; Booking Care", 26, NAVY, bold=True, leading=30, after=6),
        text("Your site stays live, your domain stays paid, and your booking system stays managed.", 10.5),
        HRFlowable(width="100%", color=RULE, thickness=1, spaceBefore=10, spaceAfter=12),
        text(f"{PRICE_YEAR} / year", 32, NAVY, bold=True, leading=38, after=2),
        text(f"About {PRICE_MONTH}/month. Billed annually in advance.", 9, after=12),
        panel([
            [label("INCLUDED"), *bullets(INCLUDED, NAVY)],
            [label("NOT INCLUDED"), *bullets(NOT_INCLUDED, SLATE)],
        ]),
        Spacer(1, 12),
        panel([[
            label("WHO IT IS FOR"),
            text("Businesses whose website and custom booking system I host and maintain. Available when "
                 "we launch a new project, and as a yearly renewal after that.", 9),
        ]]),
        Spacer(1, 12),
        label("NEXT STEP"),
        text("Ask about Care on your free site review, or renew through the contact form.", 9, NAVY, after=5),
        text(f"Book a review: {link('book')} &nbsp; | &nbsp; Contact: {link('contact')}", 9.5, NAVY, bold=True, after=8),
        text("Billed annually in advance. Renews each year unless cancelled in writing at least 30 days "
             "before the term ends. Prices in USD.", 7.5),
    ]
    SimpleDocTemplate(
        str(OUTPUT),
        pagesize=letter,
        leftMargin=MARGIN - 6, rightMargin=MARGIN - 6,  # the page frame adds 6pt of its own
        topMargin=36, bottomMargin=36,
        title="Site & Booking Care",
        author="Calvin Daniel",
    ).build(story)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
