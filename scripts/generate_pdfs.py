import os
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether,
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """Canvas de dos pasadas para calcular el número total de páginas con precisión"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        # Encabezado (a partir de la página 2)
        if self._pageNumber > 1:
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#1B5E91"))
            self.drawString(54, 755, "JUSTIMOBILE POS & CRM")
            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#64748B"))
            self.drawString(165, 755, "— Documentación Oficial SaaS Multi-Tenant")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 747, 558, 747)

        # Pie de página (en todas las páginas)
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(54, 45, 558, 45)

        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawString(54, 32, "Copyright ©2026 JustiMobile™ - Todos y cada uno de los derechos reservados")

        page_str = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(558, 32, page_str)
        self.restoreState()


def get_custom_styles():
    styles = getSampleStyleSheet()

    # Modificar o añadir estilos con la paleta de JustiMobile
    styles.add(ParagraphStyle(
        name="DocTitle",
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#1B5E91"),
        spaceAfter=4,
    ))

    styles.add(ParagraphStyle(
        name="DocSubtitle",
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#3B82F6"),
        spaceAfter=12,
    ))

    styles.add(ParagraphStyle(
        name="H1Custom",
        fontName="Helvetica-Bold",
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#1B5E91"),
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True,
    ))

    styles.add(ParagraphStyle(
        name="H2Custom",
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True,
    ))

    styles.add(ParagraphStyle(
        name="H3Custom",
        fontName="Helvetica-Bold",
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True,
    ))

    styles.add(ParagraphStyle(
        name="BodyCustom",
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=5,
    ))

    styles.add(ParagraphStyle(
        name="BulletCustom",
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#1E293B"),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3,
    ))

    styles.add(ParagraphStyle(
        name="CodeBlock",
        fontName="Courier",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#F1F5F9"),
        borderPadding=6,
        spaceBefore=4,
        spaceAfter=6,
    ))

    styles.add(ParagraphStyle(
        name="TableCell",
        fontName="Helvetica",
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor("#1E293B"),
    ))

    styles.add(ParagraphStyle(
        name="TableHeaderCell",
        fontName="Helvetica-Bold",
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor("#1B5E91"),
    ))

    return styles


def format_inline_markdown(text):
    """Convierte **bold**, *italic*, e `inline code` a tags XML compatibles con ReportLab"""
    # Escapar ampersands que no sean entidades XML
    text = re.sub(r'&(?!(?:amp|lt|gt|quot|apos);)', '&amp;', text)

    # Manejar fórmulas matemáticas LaTeX $$...$$
    def clean_math(match):
        m = match.group(1)
        m = re.sub(r'\\text\{([^}]+)\}', r'\1', m)
        m = m.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        return f'<font face="Courier" color="#1B5E91"><b>{m}</b></font>'
    text = re.sub(r'\$\$(.+?)\$\$', clean_math, text)

    # Proteger código en línea `...` antes de interpretar asteriscos
    code_placeholders = []
    def save_code(match):
        raw_code = match.group(1)
        clean_code = raw_code.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        idx = len(code_placeholders)
        code_placeholders.append(f'<font face="Courier" color="#1E3A8A"><b>{clean_code}</b></font>')
        return f'___CODE_PH_{idx}___'

    text = re.sub(r'`([^`]+)`', save_code, text)

    # Escapar < y > literales en el texto restante
    text = text.replace('<', '&lt;').replace('>', '&gt;')
    
    # Negrita **texto**
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    # Cursiva *texto*
    text = re.sub(r'(?<!\*)\*([^*]+?)\*(?!\*)', r'<i>\1</i>', text)

    # Restaurar código en línea protegido
    for idx, code_html in enumerate(code_placeholders):
        text = text.replace(f'___CODE_PH_{idx}___', code_html)

    return text


def parse_markdown_to_elements(md_content, styles):
    lines = md_content.splitlines()
    story = []
    in_code_block = False
    code_lines = []
    in_table = False
    table_raw_rows = []

    def flush_table():
        nonlocal in_table, table_raw_rows
        if not table_raw_rows:
            in_table = False
            return
        
        # Procesar filas de tabla
        table_data = []
        is_header = True
        for row in table_raw_rows:
            # Dividir columnas
            cols = [c.strip() for c in row.strip('|').split('|')]
            if not cols or all(set(c).issubset({'-', ':', ' '}) for c in cols):
                # Es la línea separadora |---|---|
                is_header = False
                continue

            cell_style = styles["TableHeaderCell"] if is_header else styles["TableCell"]
            row_cells = []
            for col in cols:
                formatted_col = format_inline_markdown(col)
                row_cells.append(Paragraph(formatted_col, cell_style))
            table_data.append(row_cells)
            is_header = False

        if table_data:
            # Calcular anchos equitativos según número de columnas
            num_cols = len(table_data[0])
            available_width = 504  # 612 - 54*2
            col_width = available_width / max(1, num_cols)
            col_widths = [col_width] * num_cols

            t = Table(table_data, colWidths=col_widths)
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#DCEAF7")),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor("#1B5E91")),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                ('TOPPADDING', (0, 0), (-1, -1), 4),
                ('LEFTPADDING', (0, 0), (-1, -1), 5),
                ('RIGHTPADDING', (0, 0), (-1, -1), 5),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#9CC2E5")),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
            ]))
            story.append(Spacer(1, 4))
            story.append(t)
            story.append(Spacer(1, 6))

        table_raw_rows = []
        in_table = False

    for line in lines:
        stripped = line.strip()

        # Manejo de bloques de código
        if stripped.startswith("```"):
            if in_code_block:
                # Cierre de bloque de código
                def format_code_line(cl):
                    cl_esc = cl.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    return cl_esc.replace(" ", "&nbsp;")
                code_text = "<br/>".join(format_code_line(l) for l in code_lines)
                story.append(Paragraph(code_text, styles["CodeBlock"]))
                story.append(Spacer(1, 4))
                code_lines = []
                in_code_block = False
            else:
                if in_table:
                    flush_table()
                in_code_block = True
                code_lines = []
            continue

        if in_code_block:
            code_lines.append(line)
            continue

        # Tablas Markdown
        if stripped.startswith("|") and stripped.endswith("|"):
            in_table = True
            table_raw_rows.append(stripped)
            continue
        elif in_table:
            flush_table()

        if not stripped:
            continue

        # Separador horizontal
        if stripped in ["---", "***", "___"]:
            story.append(Spacer(1, 3))
            story.append(HRFlowable(
                width="100%", thickness=0.75, color=colors.HexColor("#CBD5E1"),
                spaceBefore=4, spaceAfter=8
            ))
            continue

        # Título 1 (#)
        if stripped.startswith("# "):
            title_text = format_inline_markdown(stripped[2:])
            story.append(Paragraph(title_text, styles["DocTitle"]))
            continue

        # Título 2 (##)
        if stripped.startswith("## "):
            h1_text = format_inline_markdown(stripped[3:])
            story.append(Paragraph(h1_text, styles["H1Custom"]))
            continue

        # Título 3 (###)
        if stripped.startswith("### "):
            h2_text = format_inline_markdown(stripped[4:])
            story.append(Paragraph(h2_text, styles["H2Custom"]))
            continue

        # Título 4 (####)
        if stripped.startswith("#### "):
            h3_text = format_inline_markdown(stripped[5:])
            story.append(Paragraph(h3_text, styles["H3Custom"]))
            continue

        # Listas de viñetas
        if stripped.startswith(("* ", "- ")):
            bullet_text = "&bull; " + format_inline_markdown(stripped[2:])
            story.append(Paragraph(bullet_text, styles["BulletCustom"]))
            continue

        # Listas numeradas
        m_num = re.match(r'^(\d+)\.\s+(.*)$', stripped)
        if m_num:
            num, item_text = m_num.groups()
            formatted_item = f"<b>{num}.</b> " + format_inline_markdown(item_text)
            story.append(Paragraph(formatted_item, styles["BulletCustom"]))
            continue

        # Subtítulo en cursiva bajo título principal (*Laboratorio...*)
        if stripped.startswith("*") and stripped.endswith("*") and len(story) < 3:
            sub_text = format_inline_markdown(stripped[1:-1])
            story.append(Paragraph(sub_text, styles["DocSubtitle"]))
            continue

        # Párrafo ordinario
        para_text = format_inline_markdown(stripped)
        story.append(Paragraph(para_text, styles["BodyCustom"]))

    if in_table:
        flush_table()

    return story


def generate_pdf_from_markdown(md_path, pdf_path):
    print(f"Compilando: {os.path.basename(md_path)} -> {os.path.basename(pdf_path)}")
    with open(md_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    styles = get_custom_styles()
    story = parse_markdown_to_elements(md_content, styles)
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"  [OK] Generado exitosamente: {pdf_path}")


def main():
    docs_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
    manuals = [
        ("MANUAL_MASTER.md", "MANUAL_MASTER.pdf"),
        ("MANUAL_ADMIN.md", "MANUAL_ADMIN.pdf"),
        ("MANUAL_CAJERO.md", "MANUAL_CAJERO.pdf"),
        ("MANUAL_CRM.md", "MANUAL_CRM.pdf"),
        ("MANUAL_PROGRAMADOR.md", "MANUAL_PROGRAMADOR.pdf"),
        ("ANALISIS_PRUEBAS_Y_FALLAS.md", "ANALISIS_PRUEBAS_Y_FALLAS.pdf"),
        ("MANUAL_ACTIVACION_COBRO_QR.md", "MANUAL_ACTIVACION_COBRO_QR.pdf"),
        ("MANUAL_CONEXION_AFIP.md", "MANUAL_CONEXION_AFIP.pdf"),
    ]

    for md_file, pdf_file in manuals:
        md_path = os.path.join(docs_dir, md_file)
        pdf_path = os.path.join(docs_dir, pdf_file)
        if os.path.exists(md_path):
            generate_pdf_from_markdown(md_path, pdf_path)
        else:
            print(f"  [WARN] No se encontró {md_path}")

    print("\n¡Todos los manuales fueron convertidos a PDF exitosamente!")

if __name__ == "__main__":
    main()
