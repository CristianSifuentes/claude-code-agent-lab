from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Preformatted,
    Spacer, Table, TableStyle, KeepTogether,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "reproduction-manual.md"
OUTPUT = ROOT / "docs" / "mission-control-lab.pdf"

INK = colors.HexColor("#101a20")
MUTED = colors.HexColor("#5c6a70")
PAPER = colors.HexColor("#f5f7f4")
ORANGE = colors.HexColor("#bd6838")
MINT = colors.HexColor("#276b55")
LINE = colors.HexColor("#d7dfdc")
PALE = colors.HexColor("#eaf1ed")
WIDTH, HEIGHT = A4
PAGE_WIDTH = WIDTH - 40 * mm


class LabDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(20 * mm, 18 * mm, PAGE_WIDTH, HEIGHT - 38 * mm,
                      leftPadding=0, rightPadding=0, topPadding=0,
                      bottomPadding=0, id="normal")
        self.addPageTemplates(PageTemplate(id="lab", frames=frame, onPage=self.decorate))

    def decorate(self, canvas, doc):
        canvas.saveState()
        canvas.setFillColor(INK)
        canvas.rect(0, HEIGHT - 7 * mm, WIDTH, 7 * mm, fill=1, stroke=0)
        canvas.setFillColor(ORANGE)
        canvas.rect(20 * mm, HEIGHT - 5.7 * mm, 9 * mm, 1.1 * mm, fill=1, stroke=0)
        if doc.page > 1:
            canvas.setFont("Helvetica", 7)
            canvas.setFillColor(MUTED)
            canvas.drawString(20 * mm, 11 * mm, "MISSION CONTROL LAB  /  MANUAL REPRODUCIBLE")
            canvas.drawRightString(WIDTH - 20 * mm, 11 * mm, f"{doc.page:02d}")
        canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Kicker", fontName="Helvetica-Bold", fontSize=8,
                          leading=12, textColor=ORANGE, spaceAfter=8, tracking=1.1))
styles.add(ParagraphStyle(name="CoverTitle", fontName="Helvetica-Bold", fontSize=31,
                          leading=34, textColor=INK, spaceAfter=12))
styles.add(ParagraphStyle(name="CoverSub", fontName="Helvetica", fontSize=12,
                          leading=17, textColor=MUTED, spaceAfter=14))
styles.add(ParagraphStyle(name="H1x", fontName="Helvetica-Bold", fontSize=19,
                          leading=23, textColor=INK, spaceBefore=7, spaceAfter=9,
                          keepWithNext=True))
styles.add(ParagraphStyle(name="H2x", fontName="Helvetica-Bold", fontSize=12,
                          leading=15, textColor=INK, spaceBefore=8, spaceAfter=5,
                          keepWithNext=True))
styles.add(ParagraphStyle(name="H3x", fontName="Helvetica-Bold", fontSize=9.5,
                          leading=12, textColor=MINT, spaceBefore=7, spaceAfter=4,
                          keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx", fontName="Helvetica", fontSize=8.3,
                          leading=12, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", fontName="Helvetica", fontSize=7.2,
                          leading=9.5, textColor=MUTED, spaceAfter=3))
styles.add(ParagraphStyle(name="Listx", fontName="Helvetica", fontSize=8.1,
                          leading=11.4, textColor=INK, leftIndent=12,
                          firstLineIndent=-9, spaceAfter=3))
styles.add(ParagraphStyle(name="TableHead", fontName="Helvetica-Bold", fontSize=7.2,
                          leading=9.2, textColor=colors.white))
styles.add(ParagraphStyle(name="TableCell", fontName="Helvetica", fontSize=7,
                          leading=9.2, textColor=INK))
styles.add(ParagraphStyle(name="TableCellBold", fontName="Helvetica-Bold", fontSize=7,
                          leading=9.2, textColor=INK))
styles.add(ParagraphStyle(name="Quote", fontName="Helvetica-Bold", fontSize=10,
                          leading=14, textColor=INK, leftIndent=5, rightIndent=5))
styles.add(ParagraphStyle(name="Codex", fontName="Courier", fontSize=6.8,
                          leading=8.4, textColor=INK,
                          backColor=PALE, borderColor=LINE,
                          borderWidth=.5, borderPadding=7, spaceBefore=4, spaceAfter=7))
styles.add(ParagraphStyle(name="CoverSmall", fontName="Helvetica", fontSize=8,
                          leading=11, alignment=TA_CENTER, textColor=MUTED))


def inline_markup(text):
    links = []

    def save_link(match):
        label = match.group(1)
        url = match.group(2)
        links.append((label, url))
        return f"\x00LINK{len(links) - 1}\x00"

    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", save_link, text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"`([^`]+)`", r"<font name='Courier' size='7'>\1</font>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    for index, (label, url) in enumerate(links):
        safe_label = label.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        text = text.replace(f"\x00LINK{index}\x00", f"<link href='{url}' color='#276b55'>{safe_label}</link>")
    return text


def markdown_table(lines):
    parsed = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        parsed.append(cells)
    if not parsed:
        return None
    col_count = max(map(len, parsed))
    widths = [PAGE_WIDTH / col_count] * col_count
    data = []
    for row_index, row in enumerate(parsed):
        row += [""] * (col_count - len(row))
        style = "TableHead" if row_index == 0 else "TableCell"
        data.append([Paragraph(inline_markup(cell), styles[style]) for cell in row])
    table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), .45, LINE),
        ("BACKGROUND", (0, 0), (-1, 0), INK),
    ]
    for row_index in range(1, len(data)):
        if row_index % 2:
            cmds.append(("BACKGROUND", (0, row_index), (-1, row_index), PAPER))
    table.setStyle(TableStyle(cmds))
    return table


def render_manual(markdown):
    story = []
    lines = markdown.splitlines()
    i = 0
    paragraph_lines = []

    def flush_paragraph():
        if paragraph_lines:
            text = " ".join(part.strip() for part in paragraph_lines)
            story.append(Paragraph(inline_markup(text), styles["Bodyx"]))
            paragraph_lines.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            flush_paragraph()
            i += 1
            continue

        if stripped.startswith("```"):
            flush_paragraph()
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            code = "\n".join(code_lines).rstrip()
            if code:
                story.append(Preformatted(code, styles["Codex"], maxLineLength=105, splitChars=" "))
            i += 1
            continue

        if stripped.startswith("|"):
            flush_paragraph()
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            rendered = markdown_table(table_lines)
            if rendered:
                story.extend([Spacer(1, 3), rendered, Spacer(1, 5)])
            continue

        heading = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            title = inline_markup(heading.group(2))
            name = "H1x" if level == 1 else "H2x" if level == 2 else "H3x"
            story.append(Paragraph(title, styles[name]))
            i += 1
            continue

        if stripped.startswith("> "):
            flush_paragraph()
            quote = inline_markup(stripped[2:])
            box = Table([[Paragraph(quote, styles["Quote"])]], colWidths=[PAGE_WIDTH])
            box.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), PALE),
                ("BOX", (0, 0), (-1, -1), .5, LINE),
                ("LINEBEFORE", (0, 0), (0, -1), 2.5, ORANGE),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]))
            story.extend([box, Spacer(1, 6)])
            i += 1
            continue

        unordered = re.match(r"^[-+]\s+(.*)$", stripped)
        ordered = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if unordered or ordered:
            flush_paragraph()
            marker = "+" if unordered else f"{ordered.group(1)}."
            content = unordered.group(1) if unordered else ordered.group(2)
            story.append(Paragraph(f"<font color='#bd6838'><b>{marker}</b></font>  {inline_markup(content)}", styles["Listx"]))
            i += 1
            continue

        paragraph_lines.append(stripped)
        i += 1

    flush_paragraph()
    return story


if not SOURCE.exists():
    raise SystemExit(f"Missing source manual: {SOURCE}")

manual = SOURCE.read_text(encoding="utf-8")
story = [Spacer(1, 17 * mm),
         Paragraph("GUIA DE REPRODUCCION  /  CLAUDE CODE", styles["Kicker"]),
         Paragraph("Mission Control Lab", styles["CoverTitle"]),
         Paragraph("Desde una carpeta vacía hasta un sistema de agentes con datos reales de NASA, pruebas repetibles y documentación para presentar.", styles["CoverSub"])]

cover_table = Table([
    [Paragraph("PUNTO DE PARTIDA", styles["TableHead"]), Paragraph("HERRAMIENTAS", styles["TableHead"]), Paragraph("RESULTADO", styles["TableHead"])],
    [Paragraph("Carpeta vacía<br/>Git inicializado", styles["TableCell"]), Paragraph("Claude Code<br/>Node.js 20+<br/>MCP opcional", styles["TableCell"]), Paragraph("Briefing NASA<br/>3 agentes<br/>Pruebas + PDF", styles["TableCell"])],
], colWidths=[PAGE_WIDTH / 3] * 3)
cover_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), INK),
    ("BACKGROUND", (0, 1), (-1, 1), PAPER),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 9),
    ("RIGHTPADDING", (0, 0), (-1, -1), 9),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ("LINEBELOW", (0, 0), (-1, -1), .5, LINE),
]))
story += [cover_table, Spacer(1, 10 * mm),
          Paragraph("Construir rápidamente un modelo mental", styles["H2x"]),
          Paragraph("El modelo razona; Claude Code aporta herramientas y coordina el ciclo de trabajo; la persona define permisos y comprueba evidencia.", styles["Bodyx"]),
          Paragraph("Digerir complejidad rápidamente", styles["H2x"]),
          Paragraph("Cada etapa termina con archivos, salidas y criterios observables. Si el resultado difiere, la guía indica qué revisar antes de continuar.", styles["Bodyx"]),
          Spacer(1, 7 * mm),
          Paragraph("Duración orientativa: 3 horas  |  Aplicación sin dependencias npm de ejecución  |  Manual multiplataforma", styles["CoverSmall"]),
          PageBreak()]

# Omit the duplicate document title and summary lines already represented by the cover.
body_start = 0
for index, line in enumerate(manual.splitlines()):
    if line.startswith("**Objetivo:**"):
        body_start = index
        break
story.extend(render_manual("\n".join(manual.splitlines()[body_start:])))

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
doc = LabDocTemplate(str(OUTPUT), pagesize=A4, title="Mission Control Lab - Manual reproducible",
                     author="Mission Control Lab", leftMargin=20 * mm,
                     rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm)
doc.build(story)
print(OUTPUT)
