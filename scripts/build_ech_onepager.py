from pathlib import Path
import sys

from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Spacer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from update_oei_pdfs import (  # noqa: E402
    OUT,
    packet_brand_block,
    packet_callout,
    packet_card,
    packet_card_grid,
    packet_doc_for,
    packet_title,
    p,
    styles,
)


def build():
    output = OUT / "What is Entropy Compatible Hiring.pdf"
    story = [packet_brand_block(), Spacer(1, 8)]
    story += packet_title(
        "What is Entropy Compatible Hiring?",
        "Structured tools for observing operational behavior in hiring and internal contribution mapping.",
        "SOFTWARE 1.0.0 | METHODOLOGY 2.0",
    )
    story += [
        packet_callout(
            "Windows x64 desktop software",
            "Entropy Compatible Hiring (ECH) uses ten OEI-derived, role-agnostic archetypes and structured interview instruments. It helps teams observe how candidates respond to the operational conditions of their company, and provides a distinct module for exploring potential contributions among existing employees.",
        ),
        Spacer(1, 5),
        Paragraph("Two distinct uses", styles["PacketSection"]),
        packet_card_grid([[
            packet_card(
                "Candidate hiring",
                "Select one of ten interview instruments. Review an included deterministic exercise or an optional AI-assisted draft. Use private facilitator guidance to document behavioral signals in a printable evidence report.",
            ),
            packet_card(
                "Existing Employee Contribution Mapping",
                "Compare independent employee and manager responses by archetype and opportunity. Discuss agreement, disagreement, and limited opportunity. Applied exercises are optional. Developmental reports omit aggregate scores and rankings.",
            ),
        ]], [3.67 * inch, 3.67 * inch]),
        Paragraph("What ECH is designed to support", styles["PacketSection"]),
        packet_card_grid([[
            packet_card("Structured instruments", "Ten archetype-specific interview instruments with applied exercises and observation guidance."),
            packet_card("Evidence capture", "Record Supporting, Contrary, Mixed, Insufficient, or Not Assessed for each signal."),
            packet_card("Reviewable reports", "Keep evidence and its context visible for human interpretation."),
        ]], [2.45 * inch, 2.45 * inch, 2.44 * inch]),
        Spacer(1, 5),
        packet_callout(
            "Clear assessment boundaries",
            "ECH records operational behavior relevant to specific OEI archetypes. Skills, experience, technical competence, references, and broader hiring fit require separate evaluation. A bounded work exercise can test an employee contribution hypothesis.",
            background=colors.HexColor("#5b7a92"),
        ),
        Spacer(1, 6),
        Paragraph("Operating boundaries", styles["PacketCardHead"]),
        p("Participant windows run locally. Save reports before closing a case. Optional AI generation requires your OpenAI API key, with API costs billed separately. One-time purchase: $950 USD for the current version or $1,450 USD with all future versions. <link href='https://fletchergaleano.gumroad.com/l/ech' color='#39576b'>Buy on Gumroad</link>.", "PacketSmall"),
    ]
    packet_doc_for(output, title="What is Entropy Compatible Hiring?").build(story)
    print(output)


if __name__ == "__main__":
    build()
