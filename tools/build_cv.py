#!/usr/bin/env python
"""Build assets/pdf/Dongha_Choi_CV.pdf.

Usage:  pip install reportlab  &&  python tools/build_cv.py
Edit the content lists below, then re-run.
"""
from pathlib import Path

from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    CondPageBreak, Flowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

OUT = Path(__file__).resolve().parent.parent / "assets" / "pdf" / "Dongha_Choi_CV.pdf"

ME = "<u><b>Dongha Choi</b></u>"

# ----------------------------------------------------------------- content
SUMMARY = (
    "I am a Ph.D. candidate at Yonsei University developing <b>intelligent wireless systems</b> "
    "that connect learning-based communication theory with real-world prototypes. At the "
    "Intelligence Networking Lab., my research focuses on <b>AI-RAN and semantic communications</b>, "
    "including neural network interpretation, learned image compression, and over-the-air "
    "validation. Before joining the lab, I earned a B.E. from the School of Integrated Technology "
    "at Yonsei University with early graduation. I served as a teaching assistant for four years "
    "and have three years of student council experience, including serving as president of the "
    "School of Integrated Technology and as a chief executive committee member of the College of "
    "Engineering. I also enjoy solving problems across social and medical domains through "
    "practical technological solutions."
)

EDUCATION = [
    ("2023 - Present",
     "<b>Yonsei University</b>, Seoul, Republic of Korea<br/>"
     "Ph.D. Candidate <i>(Advisor: Prof. Chan-Byoung Chae)</i>"),
    ("2020 - 2022",
     "<b>Yonsei University</b>, Seoul, Republic of Korea<br/>"
     "B.E. in Integrated Technology <i>(GPA: 4.14/4.50, Early Graduation)</i>"),
]

PUBLISHED = [
    f'{ME}, Hanju Yoo, Kyungpil Lee, Dongwook Kim, and Chan-Byoung Chae, "Explainable Semantic '
    'Communications: Neural Encoder Interpretation and Prototype Validation," '
    "<i>IEEE Communications Magazine</i>, accepted for publication.",
    f'Hanju Yoo, {ME}, Songkuk Kim, Chan-Byoung Chae, and Robert W. Heath, Jr., "Symbol '
    'Distributions in Semantic Communications: A Source-Channel Equilibrium Perspective," '
    "<i>IEEE Transactions on Communications</i>, vol. 74, pp. 13842-13855, 2026.",
    f'Hanju Yoo, {ME}, Yonghwi Kim, Yoontae Kim, Songkuk Kim, Chan-Byoung Chae, and Robert W. '
    'Heath, Jr., "Bridging Neural Networks and Wireless Systems with MIMO-OFDM Semantic '
    'Communications," <i>IEEE Wireless Communications</i>, vol. 32, no. 5, pp. 48-55, 2025.',
    f'{ME} and Chan-Byoung Chae, "A Study on the Transformer-based Equalizer in Semantic '
    'Communication Systems," in <i>Proceedings of the Symposium of the Korean Institute of '
    "Communications and Information Sciences</i>, pp. 962-963, 2024.",
]

IN_PREPARATION = [
    f'Jungwoo Kim, Hyeonjin Lee, {ME}, Yoonjung Lee, Kyungpil Lee, Dongwook Kim, Takki Yu, '
    'Chan-Byoung Chae, and Jong-Seok Lee, "Context-guided Egocentric RGB-LiDAR Multimodal '
    'Compression," submitted to <i>IEEE/CVF Conference on Computer Vision and Pattern '
    'Recognition (CVPR)</i>, 2027.',
    f'{ME}, Jungwoo Kim, Hyeonjin Lee, Yoonjung Lee, Jong-Seok Lee, and Chan-Byoung Chae, '
    '"Multimodal Semantic Communications for Physical AI: Shared Context Learning and Prototype '
    'Validation," <i>to be submitted</i>.',
    f'Hanju Yoo, {ME}, Songkuk Kim, and Chan-Byoung Chae, "Back to the Bits: Parametric Symbol '
    'Compression for Semantic O-RAN Fronthaul," <i>to be submitted</i>.',
    f'{ME}, Hanju Yoo, and Chan-Byoung Chae, "Steganography Semantic Communications: '
    'Architectures and Prototype Validation," <i>to be submitted</i>.',
]

DEMONSTRATIONS = [
    ("Nov. 11-13, 2026",
     "<b>AI-RAN Alliance All-Member Meeting 2026</b>, Seoul, Republic of Korea<br/>"
     "<i>Semantic Communications for Physical AI</i> (with SK Telecom)"),
    ("Dec. 8-12, 2025",
     "<b>IEEE GLOBECOM 2025</b>, Taipei, Taiwan<br/>"
     "<i>Secure Semantic Communications with Steganography</i>"),
    ("Jun. 15-20, 2025",
     "<b>IEEE IMS 2025</b>, San Francisco, USA<br/>"
     "<i>Real-Time Semantic Communications with Transparent AR Glasses</i> (with Sensorview)"),
    ("May 14-15, 2025",
     "<b>IEEE 6G Summit Dresden 2025</b>, Dresden, Germany<br/>"
     "<i>Real-Time Semantic Communications with Transparent AR Glasses</i>, as part of the "
     "Real-Time 6G Wireless Systems exhibition"),
]

AWARDS = [
    ("Feb. 2025",
     "<b>Honor Prize</b>, 31st Samsung Humantech Paper Award <i>(Co-recipient: Hanju Yoo)</i>"),
    ("Mar. 2022",
     "<b>Full Scholarship for Undergraduate</b><br/>"
     "<i>Issued by Kwanjeong Educational Foundation</i>"),
    ("Aug. 2021", "<b>Highest Honors</b>, &lt;1% in college of engineering"),
    ("Feb. 2020", "<b>Best Dreamer Award</b>, HS Valedictorian"),
]

EXPERIENCE = [
    ("Dec. 2024 - Jan. 2025",
     "<b>Visiting Researcher</b>, Singapore University of Technology and Design<br/>"
     "<i>Hosted by Prof. Jihong Park; collaborative research on semantic communications.</i>"),
    ("2022 - 2025",
     "<b>Teaching Assistant</b>, Yonsei University<br/>"
     "<i>Courses:</i> Computational Thinking and SW Programming<br/>"
     "Engineering Information Processing<br/>"
     "Understanding the World with Data<br/>"
     "<i>Led weekly 4-hour Python, C, and SQL sessions and prepared course materials and "
     "examinations.</i>"),
]

PROJECTS = [
    ("2022 - 2023",
     "<b>EKG Meets AI: Predicting H2FPEF Using Deep Learning</b><br/>"
     "Integrated Medical Science Research Program, Severance, Yonsei University"),
    ("2018 - 2019",
     "<b>Calculator for Calculus</b><br/>"
     "Android application for differentiating and integrating polynomial functions; "
     "more than 1,500 downloads"),
]

SERVICE = [
    ("Jul. 2026", "<b>Reviewer</b>, IEEE Journal of Selected Topics in Signal Processing (1)"),
]

SKILLS = [
    ("Languages",
     "Korean (Native), English (Fluent; TOEIC 920, TEPS 371), Chinese (Intermediate; HSK IV 280)"),
    ("EECS",
     "Communications Theory, Information Theory, Machine Learning (Deep Learning and "
     "Reinforcement Learning), Data Management, Digital System Design, and Computer Systems "
     "Programming"),
    ("Programming",
     "Python, TensorFlow, PyTorch, MATLAB, C (Fluent); JavaScript, HTML (Intermediate)"),
]

# ------------------------------------------------------------------ layout
MARGIN_X = 18 * mm
MARGIN_TOP = 15 * mm
MARGIN_BOTTOM = 15 * mm
WIDTH = A4[0] - 2 * MARGIN_X
DATE_COL = 38 * mm
NUM_COL = 6 * mm
INK = HexColor("#222222")

NAME = ParagraphStyle("name", fontName="Times-Bold", fontSize=14, leading=17,
                      alignment=TA_CENTER, spaceAfter=4)
CONTACT = ParagraphStyle("contact", fontName="Times-Roman", fontSize=9.2, leading=11.5,
                         alignment=TA_CENTER, textColor=INK)
BODY = ParagraphStyle("body", fontName="Times-Roman", fontSize=9.15, leading=11.6,
                      textColor=black)
DATE = ParagraphStyle("date", fontName="Times-Roman", fontSize=8.9, leading=11.2)
SUBHEAD = ParagraphStyle("subhead", fontName="Times-Bold", fontSize=9.5, leading=11.5,
                         spaceBefore=4, spaceAfter=2)
PUB = ParagraphStyle("pub", fontName="Times-Roman", fontSize=8.7, leading=10.7)


class SectionHeading(Flowable):
    """Bold section title with a rule underneath."""

    def __init__(self, text):
        super().__init__()
        self.text = text

    def wrap(self, avail_width, avail_height):
        self.width = avail_width
        return avail_width, 15.5

    def draw(self):
        c = self.canv
        c.setFont("Times-Bold", 11.6)
        c.setFillColor(black)
        c.drawString(0, 3.9, self.text)
        c.setStrokeColor(INK)
        c.setLineWidth(0.6)
        c.setLineCap(1)
        c.line(0, 0, self.width, 0)


def section(title, min_body=40):
    # Keep the heading together with the start of its body.
    return [CondPageBreak(7 + 15.5 + min_body), Spacer(1, 7), SectionHeading(title)]


def entries(rows):
    data = [[Paragraph(left, DATE), Paragraph(right, BODY)] for left, right in rows]
    table = Table(data, colWidths=[DATE_COL, WIDTH - DATE_COL])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return table


def numbered(items):
    data = [[Paragraph(f"{i}.", PUB), Paragraph(text, PUB)] for i, text in enumerate(items, 1)]
    table = Table(data, colWidths=[NUM_COL, WIDTH - NUM_COL])
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]))
    return table


def page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 8)
    canvas.setFillGray(0.4)
    canvas.drawRightString(A4[0] - MARGIN_X, 8 * mm, str(doc.page))
    canvas.restoreState()


def build():
    story = [
        Paragraph("Dongha Choi", NAME),
        Paragraph("School of Integrated Technology, Yonsei University<br/>"
                  "elijah1030@yonsei.ac.kr", CONTACT),
        Spacer(1, 5),
    ]
    story += section("SUMMARY") + [Paragraph(SUMMARY, BODY)]
    story += section("EDUCATION") + [entries(EDUCATION)]
    story += section("PUBLICATIONS") + [
        Paragraph("Published and Accepted Manuscripts", SUBHEAD), numbered(PUBLISHED),
        Paragraph("Manuscripts Under Review / In Preparation", SUBHEAD), numbered(IN_PREPARATION),
    ]
    story += section("SYSTEM DEMONSTRATIONS") + [entries(DEMONSTRATIONS)]
    story += section("AWARDS AND HONORS") + [entries(AWARDS)]
    story += section("EXPERIENCE", min_body=40) + [entries(EXPERIENCE)]
    story += section("PROJECTS") + [entries(PROJECTS)]
    story += section("PROFESSIONAL SERVICE", min_body=20) + [entries(SERVICE)]
    story += section("SKILLS") + [entries(SKILLS)]

    doc = SimpleDocTemplate(
        str(OUT), pagesize=A4,
        # SimpleDocTemplate frames add 6 pt of padding on every side.
        leftMargin=MARGIN_X - 6, rightMargin=MARGIN_X - 6,
        topMargin=MARGIN_TOP - 6, bottomMargin=MARGIN_BOTTOM - 6,
        title="Dongha Choi - Curriculum Vitae", author="Dongha Choi",
    )
    doc.build(story, onFirstPage=page_number, onLaterPages=page_number)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
