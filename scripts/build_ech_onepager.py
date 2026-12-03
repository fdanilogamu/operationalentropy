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
        "RESEARCH PROTOTYPE | VERSION 0.1.3 BETA",
    )
    story += [
        packet_callout(
            "A Windows desktop research prototype",
            "Entropy Compatible Hiring (ECH) uses ten OEI-derived, role-agnostic archetypes and structured interview instruments. It helps teams observe how candidates respond to the operational conditions of their company, and provides a distinct module for exploring potential contributions among existing employees.",
        ),
        Spacer(1, 5),
        Paragraph("Two distinct uses", styles["PacketSection"]),
        packet_card_grid([[
            packet_card(
                "Candidate hiring",
                "Choose an archetype, add company context, review and approve an applied exercise, then record supporting, contrary, or insufficient behavioral evidence. The report provides evidence for human review during role-specific evaluation.",
            ),
            packet_card(
                "Existing Employee Contribution Mapping",
                "Employee reflection and manager observation remain separate. Their comparison highlights convergence, discrepancy, and missing evidence, then suggests an archetype for a bounded work exercise.",
            ),
        ]], [3.67 * inch, 3.67 * inch]),
        Paragraph("What ECH is designed to support", styles["PacketSection"]),
        packet_card_grid([[
            packet_card("Structured instruments", "Ten archetype-specific interview instruments with applied exercises and observation guidance."),
            packet_card("Evidence capture", "Record what was observed, what was contrary, and what remains insufficient."),
            packet_card("Reviewable reports", "Keep evidence and its context visible for human interpretation."),
        ]], [2.45 * inch, 2.45 * inch, 2.44 * inch]),
        Spacer(1, 5),
        packet_callout(
            "Clear assessment boundaries",
            "ECH records operational behavior relevant to specific OEI archetypes. Skills, experience, technical competence, references, and broader hiring fit require separate evaluation. A bounded work exercise can test an employee contribution hypothesis.",
            background=colors.HexColor("#5b7a92"),
        ),
        Spacer(1, 6),
        Paragraph("Prototype limitations", styles["PacketCardHead"]),
        p("Session data clears when the application closes or a case concludes. AI-assisted exercise generation requires a user-supplied OpenAI API key. Participant views open in local windows. See the <link href='https://operationalentropy.com/entropy-compatible-hiring/' color='#39576b'>prototype and release notes</link>.", "PacketSmall"),
    ]
    packet_doc_for(output, title="What is Entropy Compatible Hiring?").build(story)
    print(output)


if __name__ == "__main__":
    build()
