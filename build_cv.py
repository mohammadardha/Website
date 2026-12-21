"""Build the one-page CV served at /cv.pdf. All content is taken from the
user's own CV (CV_Ardha_English.docx) or from mohammadardha.ai.id."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether)

OUT = "/home/ubuntu/site-work/cv.pdf"
ACCENT = colors.HexColor("#0f6e74")
INK = colors.HexColor("#1c1c1c")
MUTED = colors.HexColor("#5a5a5a")
RULE = colors.HexColor("#d8e3e3")

PW, PH = A4
M = 15 * mm

S = float(os.environ.get("S", "1.30"))

def st(name, size, leading=None, color=INK, space_before=0, space_after=0,
       font="Helvetica", align=0):
    return ParagraphStyle(name, fontName=font, fontSize=size * S,
                          leading=(leading or size * 1.28) * S, textColor=color,
                          spaceBefore=space_before * S, spaceAfter=space_after * S,
                          alignment=align)

NAME = st("name", 24, 26, font="Helvetica-Bold", space_after=2)
ROLE = st("role", 11, 13, color=ACCENT, font="Helvetica-Bold", space_after=1)
CONTACT = st("contact", 8.6, 11, color=MUTED)
H2 = st("h2", 9.2, 11, color=ACCENT, font="Helvetica-Bold", space_before=9, space_after=3)
BODY = st("body", 8.9, 11.6, align=TA_JUSTIFY)
ITEM = st("item", 8.9, 11.4)
ITEMQ = st("itemq", 8.9, 11.4, align=TA_JUSTIFY)
SMALL = st("small", 8.2, 10.4, color=MUTED)

def h2(text):
    t = Table([[Paragraph(text.upper(), H2)]], colWidths=[PW - 2 * M])
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.6, RULE),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    return [Spacer(1, 3 * S), t]

def bullet(text, style=ITEMQ):
    t = Table([[Paragraph("•", style), Paragraph(text, style)]],
              colWidths=[3.4 * mm, PW - 2 * M - 3.4 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0.5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
    return t

def pub(n, text, venue):
    left = Paragraph(f"<b>{n}.</b> {text}", st("pub", 8.7, 11.1))
    right = Paragraph(venue, st("venue", 8.2, 10.4, color=MUTED))
    t = Table([[left, right]], colWidths=[PW - 2 * M - 36 * mm, 36 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.0)]))
    return t

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(ACCENT)
    canvas.setLineWidth(2.2)
    canvas.line(M, PH - 11 * mm, PW - M, PH - 11 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 7.4)
    canvas.drawString(M, 8.5 * mm, "Mohammad Ardha — curriculum vitae")
    canvas.drawRightString(PW - M, 8.5 * mm, "mohammadardha.ai.id")
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=M, rightMargin=M, topMargin=14 * mm, bottomMargin=13 * mm,
                      title="Mohammad Ardha — Curriculum Vitae",
                      author="Mohammad Ardha",
                      subject="Remote sensing and geoinformatics researcher, BRIN")
frame = Frame(M, 13 * mm, PW - 2 * M, PH - 27 * mm, id="main",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="cv", frames=[frame], onPage=on_page)])

story = []
story.append(Paragraph("Mohammad Ardha, S.Si", NAME))
story.append(Paragraph("Remote sensing and geoinformatics researcher", ROLE))
story.append(Paragraph(
    "Research Center for Geoinformatics (PRGI), National Research and Innovation Agency (BRIN), Cibinong, Indonesia<br/>"
    "mohammad.ardha@brin.go.id &nbsp;·&nbsp; mohammadardha.ai.id<br/>"
    "ORCID 0009-0008-8562-9225 &nbsp;·&nbsp; Scopus 57214826501 &nbsp;·&nbsp; Google Scholar", CONTACT))

story += h2("Profile")
story.append(Paragraph(
    "Researcher at the Research Center for Geoinformatics (PRGI) of BRIN. My work measures change from space: "
    "land subsidence in Jakarta and along Java's north coast with Sentinel-1 InSAR, flood and fire "
    "mapping, land cover change and food security, and Earth Engine applications that put these "
    "results in front of planners and local agencies.", BODY))

story += h2("Research focus")
for b in [
    "InSAR land subsidence (multi-track SBAS) and its link to groundwater policy",
    "Flood and inundation modelling with multisensor satellite and LiDAR data",
    "Land cover and land use change, food security, burned area mapping",
    "Operational Earth Engine applications for government users",
]:
    story.append(bullet(b))

story += h2("Education")
story.append(Paragraph("<b>S-1 (BSc) Geography</b> — Gadjah Mada University (UGM), Yogyakarta", ITEM))

story += h2("Professional experience")
story.append(Paragraph("<b>Researcher</b> — Research Center for Geoinformatics (PRGI), BRIN (current)", ITEM))
story.append(Paragraph("<b>Aerial photography officer</b> — palm oil industry, private sector (before BRIN)", ITEM))

story += h2("Award")
story.append(Paragraph("<b>Best Researcher</b> — Research Center for Geoinformatics (PRGI), National Research and Innovation Agency (BRIN), 2025; center-wide award and Best Researcher of the Geoanalysis research group", ITEM))

story += h2("Research metrics")
story.append(Paragraph(
    "Scopus: 27 documents, 150 citations, h-index 8 &nbsp;&nbsp;|&nbsp;&nbsp; "
    "Google Scholar: 242 citations, h-index 10 &nbsp;&nbsp;·&nbsp;&nbsp; checked 12 December 2026", ITEM))

story += h2("Selected publications")
pubs = [
    ("Current land subsidence in Jakarta: a multi-track SBAS InSAR analysis during 2017–2022 using C-band SAR data. "
     "<i>Geocarto International</i>, 2024. doi:10.1080/10106049.2024.2364726", "42 citations"),
    ("Land cover change and food security in Central Sumba: challenges and opportunities in the decentralization era "
     "in Indonesia. <i>Land</i>, 2023. doi:10.3390/land12051043", "39 citations"),
    ("Technical and policy analysis: time series of land subsidence for the evaluation of the Jakarta groundwater-free "
     "zone. <i>Urban Science</i>, 2025. doi:10.3390/urbansci9030067", "17 citations"),
    ("Flood inundation prediction model related to land subsidence with LiDAR in North Coastal Jakarta. <i>Geoinformation Science Symposium (GSS) 61</i>, 2024. doi:10.1117/12.3009685", ""),
    ("Flood vulnerability analysis using multi-sensor satellite imagery-based on multi-parameter to support national "
     "urban flood resilience program. Springer, 2025. doi:10.1007/978-3-031-82311-4_20", ""),
]
for i, (t, v) in enumerate(pubs, 1):
    story.append(pub(i, t, v))
story.append(Paragraph("Full list — 31 works: mohammadardha.ai.id/publications.html", SMALL))

doc.build(story)

from pypdf import PdfReader
print("pages:", len(PdfReader(OUT).pages), "| size:", os.path.getsize(OUT), "bytes")
