import os
import re
from typing import List, Callable, Optional
import pymupdf
from PIL import Image

# Prevent decompression bomb attacks
Image.MAX_IMAGE_PIXELS = 100_000_000


def pdf_to_docx(
    pdf_path: str,
    docx_path: str,
    start_page: int = 0,
    end_page: Optional[int] = None,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert PDF to editable DOCX format preserving layout, tables, fonts, and images.
    Powered by pdf2docx.
    """
    from pdf2docx import Converter

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    os.makedirs(os.path.dirname(os.path.abspath(docx_path)), exist_ok=True)

    if progress_callback:
        progress_callback(1, 10, "Analyzing PDF structure and layout...")

    cv = Converter(pdf_path)
    try:
        if progress_callback:
            progress_callback(4, 10, "Reconstructing text, tables and graphics...")
        cv.convert(docx_path, start=start_page, end=end_page)
        if progress_callback:
            progress_callback(10, 10, "Conversion complete!")
    finally:
        cv.close()

    return docx_path


def docx_to_pdf(
    docx_path: str,
    pdf_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert DOCX document to PDF.
    Tries Windows native Word automation for 100% exact rendering,
    or falls back to python-docx + reportlab.
    """
    if not os.path.exists(docx_path):
        raise FileNotFoundError(f"DOCX not found: {docx_path}")

    os.makedirs(os.path.dirname(os.path.abspath(pdf_path)), exist_ok=True)

    if progress_callback:
        progress_callback(1, 4, "Preparing document...")

    converted = False
    try:
        import win32com.client
        import pythoncom
        pythoncom.CoInitialize()
        word = win32com.client.DispatchEx("Word.Application")
        word.Visible = False
        try:
            if progress_callback:
                progress_callback(2, 4, "Exporting via Word engine...")
            doc = word.Documents.Open(os.path.abspath(docx_path))
            doc.SaveAs(os.path.abspath(pdf_path), FileFormat=17)
            doc.Close()
            converted = True
        finally:
            word.Quit()
            pythoncom.CoUninitialize()
    except Exception:
        converted = False

    if not converted:
        if progress_callback:
            progress_callback(2, 4, "Converting document content...")
        import html
        import io
        import docx
        from docx.text.paragraph import Paragraph as DocxParagraph
        from docx.table import Table as DocxTable
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import (
            SimpleDocTemplate,
            Paragraph,
            Spacer,
            Table,
            TableStyle,
            PageBreak,
            Image as RLImage,
        )
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors
        from PIL import Image as PILImage

        doc = docx.Document(docx_path)
        page_w, page_h = letter
        pdf_doc = SimpleDocTemplate(
            pdf_path,
            pagesize=letter,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40,
        )
        avail_w = page_w - 80
        avail_h = page_h - 80
        styles = getSampleStyleSheet()
        elements = []

        normal_style = ParagraphStyle(
            name="DocxNormal",
            parent=styles["Normal"],
            fontSize=11,
            leading=15,
        )
        cell_style = ParagraphStyle(
            name="DocxCell",
            parent=styles["Normal"],
            fontSize=9,
            leading=12,
        )

        heading_sizes = {
            "Title": (24, True),
            "Subtitle": (15, False),
            "Heading 1": (20, True),
            "Heading 2": (16, True),
            "Heading 3": (13, True),
            "Heading 4": (12, True),
        }

        def _append_paragraph(p: DocxParagraph):
            style_name = p.style.name if p.style and p.style.name else ""
            base_pt, default_bold = heading_sizes.get(style_name, (11, False))

            if p.text.strip():
                rich_parts = []
                max_pt = base_pt
                for run in p.runs:
                    txt = html.escape(run.text)
                    if not txt:
                        continue
                    attrs = []
                    try:
                        if run.font and run.font.color and run.font.color.rgb:
                            attrs.append(f'color="#{run.font.color.rgb}"')
                    except Exception:
                        pass
                    if run.font and run.font.size:
                        pt = max(6, min(int(run.font.size.pt), 36))
                    else:
                        pt = base_pt
                    if pt > max_pt:
                        max_pt = pt
                    if pt != 11 or attrs:
                        attrs.append(f'size="{pt}"')
                    if attrs:
                        txt = f'<font {" ".join(attrs)}>{txt}</font>'
                    if run.bold or (default_bold and run.bold is None):
                        txt = f'<b>{txt}</b>'
                    if run.italic:
                        txt = f'<i>{txt}</i>'
                    if run.underline:
                        txt = f'<u>{txt}</u>'
                    rich_parts.append(txt)

                if rich_parts:
                    markup = "".join(rich_parts)
                else:
                    markup = html.escape(p.text)
                    if default_bold:
                        markup = f"<b>{markup}</b>"
                p_style = ParagraphStyle(
                    name=f"DocxPara_{max_pt}",
                    parent=normal_style,
                    fontSize=max_pt,
                    leading=max(15, int(max_pt * 1.28)),
                )
                elements.append(Paragraph(markup, p_style))
                elements.append(Spacer(1, 6))

            # Render any inline images inside this paragraph
            try:
                blips = p._element.xpath(".//*[local-name()='blip']")
                for blip in blips:
                    r_id = blip.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
                    if r_id and r_id in doc.part.related_parts:
                        blob = doc.part.related_parts[r_id].blob
                        pil_img = PILImage.open(io.BytesIO(blob))
                        iw, ih = pil_img.size
                        if iw > 0 and ih > 0:
                            scale = min(avail_w / iw, (avail_h * 0.65) / ih, 1.0)
                            elements.append(RLImage(io.BytesIO(blob), width=iw * scale, height=ih * scale))
                            elements.append(Spacer(1, 6))
            except Exception:
                pass

            # Preserve explicit page breaks
            try:
                if p._element.xpath(".//*[local-name()='br' and @*[local-name()='type']='page']"):
                    elements.append(PageBreak())
            except Exception:
                pass

        def _append_table(t: DocxTable):
            table_data = []
            for row in t.rows:
                row_data = [
                    Paragraph(html.escape(cell.text.strip()).replace("\n", "<br/>"), cell_style)
                    for cell in row.cells
                ]
                table_data.append(row_data)
            if table_data:
                col_count = max(len(r) for r in table_data)
                col_w = avail_w / max(col_count, 1)
                rep_table = Table(
                    table_data,
                    colWidths=[col_w] * col_count,
                    repeatRows=1 if len(table_data) > 1 else 0,
                )
                rep_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.whitesmoke),
                    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                    ('TOPPADDING', (0, 0), (-1, -1), 4),
                    ('LEFTPADDING', (0, 0), (-1, -1), 5),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 5),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ]))
                elements.append(rep_table)
                elements.append(Spacer(1, 10))

        for child in doc.element.body:
            tag = child.tag.split("}")[-1]
            if tag == "p":
                _append_paragraph(DocxParagraph(child, doc))
            elif tag == "tbl":
                _append_table(DocxTable(child, doc))

        if not elements:
            elements.append(Paragraph("(Empty Document)", normal_style))

        pdf_doc.build(elements)

    if progress_callback:
        progress_callback(4, 4, "Done!")

    return pdf_path


def pdf_to_excel(
    pdf_path: str,
    xlsx_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Extract tables and structured data from PDF into an Excel (.xlsx) workbook.
    """
    import pdfplumber
    import openpyxl

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    wb = openpyxl.Workbook()
    default_sheet = wb.active
    has_any_data = False

    with pdfplumber.open(pdf_path) as pdf:
        total_pages = len(pdf.pages)
        for idx, page in enumerate(pdf.pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Extracting tables from page {idx + 1}...")

            tables = page.extract_tables()
            if not tables:
                text = page.extract_text()
                if text and text.strip():
                    lines = [line.split() for line in text.split("\n") if line.strip()]
                    if lines:
                        sheet = wb.create_sheet(title=f"Page {idx + 1}")
                        has_any_data = True
                        for r_idx, row in enumerate(lines, start=1):
                            for c_idx, val in enumerate(row, start=1):
                                sheet.cell(row=r_idx, column=c_idx, value=val)
                continue

            for t_idx, table in enumerate(tables):
                sheet_title = f"P{idx + 1}_T{t_idx + 1}"[:31]
                sheet = wb.create_sheet(title=sheet_title)
                has_any_data = True

                for r_idx, row in enumerate(table, start=1):
                    for c_idx, val in enumerate(row, start=1):
                        sheet.cell(row=r_idx, column=c_idx, value=val if val is not None else "")

    if has_any_data and default_sheet in wb.worksheets:
        wb.remove(default_sheet)
    elif not has_any_data:
        default_sheet.title = "No Tables Found"
        default_sheet.cell(row=1, column=1, value="No tables or text detected in PDF.")

    os.makedirs(os.path.dirname(os.path.abspath(xlsx_path)), exist_ok=True)
    wb.save(xlsx_path)
    wb.close()
    return xlsx_path


def pdf_to_images(
    pdf_path: str,
    output_dir: str,
    image_format: str = "PNG",
    dpi: int = 200,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> List[str]:
    """Render every page of PDF into images (PNG or JPEG). Clamps DPI to prevent memory exhaustion DoS."""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    # Clamping DPI to safe, high-resolution bounds (36-600) prevents memory allocation crashes
    safe_dpi = max(36, min(int(dpi), 600))
    abs_output_dir = os.path.abspath(output_dir)
    os.makedirs(abs_output_dir, exist_ok=True)
    raw_name = os.path.splitext(os.path.basename(pdf_path))[0]
    base_name = re.sub(r'[^a-zA-Z0-9_\-\.]', '_', raw_name) or "doc"
    output_images = []
    ext = "jpg" if image_format.upper() in ("JPG", "JPEG") else "png"

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Rendering page {idx + 1} ({safe_dpi} DPI)...")
            page = doc[idx]
            pix = page.get_pixmap(dpi=safe_dpi)
            out_file = os.path.join(abs_output_dir, f"{base_name}_page_{idx + 1:03d}.{ext}")
            pix.save(out_file)
            output_images.append(out_file)
    finally:
        doc.close()

    return output_images


def images_to_pdf(
    image_paths: List[str],
    output_path: str,
    page_size: str = "fit",
    orientation: str = "auto",
    margin: int = 0,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """Combine multiple images into a single clean PDF."""
    if not image_paths:
        raise ValueError("No images provided.")

    pdf_doc = pymupdf.open()
    total = len(image_paths)

    try:
        for idx, img_path in enumerate(image_paths):
            if not os.path.exists(img_path):
                continue
            if progress_callback:
                progress_callback(idx + 1, total, f"Adding image {idx + 1} of {total}...")

            with Image.open(img_path) as img:
                img_w, img_h = img.size

            if page_size.lower() == "a4":
                pw, ph = 595.28, 841.89
                if (orientation == "landscape") or (orientation == "auto" and img_w > img_h):
                    pw, ph = ph, pw
            elif page_size.lower() == "letter":
                pw, ph = 612.0, 792.0
                if (orientation == "landscape") or (orientation == "auto" and img_w > img_h):
                    pw, ph = ph, pw
            else:
                pw, ph = float(img_w), float(img_h)

            page = pdf_doc.new_page(width=pw, height=ph)
            safe_margin = max(0, min(int(margin), int(min(pw, ph) / 4)))
            rect = pymupdf.Rect(safe_margin, safe_margin, pw - safe_margin, ph - safe_margin)
            page.insert_image(rect, filename=img_path, keep_proportion=True)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        pdf_doc.save(output_path, deflate=True)
    finally:
        pdf_doc.close()

    return output_path


def pdf_to_text(
    pdf_path: str,
    txt_path: str,
    preserve_layout: bool = True,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """Extract text from PDF to text file."""
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    text_content = []

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Extracting text from page {idx + 1}...")
            page = doc[idx]
            page_text = page.get_text("text", sort=preserve_layout)
            text_content.append(f"--- [PAGE {idx + 1}] ---\n\n{page_text}\n")

        os.makedirs(os.path.dirname(os.path.abspath(txt_path)), exist_ok=True)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(text_content))
    finally:
        doc.close()

    return txt_path


def extract_images_from_pdf(
    pdf_path: str,
    output_dir: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> List[str]:
    """
    Extract all raw embedded images from PDF without re-rendering or losing quality.
    Enforces strict path traversal mitigation and extension whitelisting.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    abs_output_dir = os.path.abspath(output_dir)
    os.makedirs(abs_output_dir, exist_ok=True)
    raw_name = os.path.splitext(os.path.basename(pdf_path))[0]
    base_name = re.sub(r'[^a-zA-Z0-9_\-\.]', '_', raw_name) or "doc"
    ALLOWED_IMG_EXTS = {"png", "jpeg", "jpg", "jpx", "jbig2", "tiff", "bmp", "webp"}
    extracted = []

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    processed_xrefs = set()
    img_counter = 1

    try:
        for p_idx in range(total_pages):
            if progress_callback:
                progress_callback(p_idx + 1, total_pages, f"Scanning page {p_idx + 1} for embedded images...")
            page = doc[p_idx]
            image_list = page.get_images(full=True)
            for img_info in image_list:
                xref = img_info[0]
                if xref in processed_xrefs:
                    continue
                processed_xrefs.add(xref)

                try:
                    base_image = doc.extract_image(xref)
                    image_bytes = base_image["image"]
                    raw_ext = str(base_image.get("ext", "png")).lower()
                    ext = raw_ext if raw_ext in ALLOWED_IMG_EXTS else "png"
                    
                    filename = f"{base_name}_img_{img_counter:03d}.{ext}"
                    out_name = os.path.normpath(os.path.join(abs_output_dir, filename))
                    
                    # Prevent directory traversal
                    if not os.path.abspath(out_name).startswith(abs_output_dir):
                        continue

                    with open(out_name, "wb") as f:
                        f.write(image_bytes)
                    extracted.append(out_name)
                    img_counter += 1
                except Exception:
                    pass
    finally:
        doc.close()

    return extracted


def pdf_to_pptx(
    pdf_path: str,
    pptx_path: str,
    dpi: int = 150,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert PDF document into editable Microsoft PowerPoint (.pptx) slides.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    from pptx import Presentation
    from pptx.util import Inches, Pt
    import io

    safe_dpi = max(36, min(int(dpi), 600))
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    prs = Presentation()

    # Set slide dimensions from the first page aspect ratio
    if total_pages > 0:
        first_rect = doc[0].rect
        prs.slide_width = Inches(first_rect.width / 72.0)
        prs.slide_height = Inches(first_rect.height / 72.0)

    blank_layout = prs.slide_layouts[6]

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Converting page {idx + 1} to slide...")

            page = doc[idx]
            slide = prs.slides.add_slide(blank_layout)

            # High-resolution page background image
            pix = page.get_pixmap(dpi=safe_dpi)
            img_stream = io.BytesIO(pix.tobytes("png"))
            slide.shapes.add_picture(img_stream, 0, 0, width=prs.slide_width, height=prs.slide_height)

        os.makedirs(os.path.dirname(os.path.abspath(pptx_path)), exist_ok=True)
        prs.save(pptx_path)
    finally:
        doc.close()

    return pptx_path


def pptx_to_pdf(
    pptx_path: str,
    pdf_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert Microsoft PowerPoint (.pptx) presentation to standard PDF.
    Uses Windows PowerPoint COM engine if installed, or falls back to python-pptx + reportlab.
    """
    if not os.path.exists(pptx_path):
        raise FileNotFoundError(f"PowerPoint file not found: {pptx_path}")

    os.makedirs(os.path.dirname(os.path.abspath(pdf_path)), exist_ok=True)

    if progress_callback:
        progress_callback(1, 4, "Preparing presentation...")

    converted = False
    try:
        import win32com.client
        import pythoncom
        pythoncom.CoInitialize()
        ppt_app = win32com.client.DispatchEx("PowerPoint.Application")
        try:
            if progress_callback:
                progress_callback(2, 4, "Exporting slides via PowerPoint engine...")
            deck = ppt_app.Presentations.Open(os.path.abspath(pptx_path), WithWindow=False)
            deck.SaveAs(os.path.abspath(pdf_path), 32)  # 32 = ppSaveAsPDF
            deck.Close()
            converted = True
        finally:
            ppt_app.Quit()
            pythoncom.CoUninitialize()
    except Exception:
        converted = False

    if not converted:
        if progress_callback:
            progress_callback(2, 4, "Extracting slide contents...")

        import html
        import io
        from pptx import Presentation
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.platypus import (
            SimpleDocTemplate,
            Paragraph,
            Spacer,
            PageBreak,
            Table,
            TableStyle,
            Image as RLImage,
        )
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from PIL import Image as PILImage

        prs = Presentation(pptx_path)
        page_w, page_h = landscape(letter)
        pdf_doc = SimpleDocTemplate(
            pdf_path,
            pagesize=(page_w, page_h),
            leftMargin=36,
            rightMargin=36,
            topMargin=36,
            bottomMargin=36,
        )
        avail_w = page_w - 72
        avail_h = page_h - 120
        styles = getSampleStyleSheet()
        elements = []

        for s_idx, slide in enumerate(prs.slides):
            if s_idx > 0:
                elements.append(PageBreak())
            elements.append(Paragraph(f"<b>Slide {s_idx + 1}</b>", styles["Heading2"]))
            elements.append(Spacer(1, 8))

            sorted_shapes = sorted(
                slide.shapes,
                key=lambda sh: (getattr(sh, "top", 0) or 0, getattr(sh, "left", 0) or 0),
            )
            for shape in sorted_shapes:
                if shape.has_text_frame:
                    for paragraph in shape.text_frame.paragraphs:
                        rich_parts = []
                        max_pt = 11
                        for run in paragraph.runs:
                            txt = html.escape(run.text)
                            if not txt:
                                continue
                            attrs = []
                            try:
                                if run.font and run.font.color and run.font.color.rgb:
                                    attrs.append(f'color="#{run.font.color.rgb}"')
                            except Exception:
                                pass
                            if run.font and run.font.size:
                                pt = max(6, min(int(run.font.size.pt), 36))
                                if pt > max_pt:
                                    max_pt = pt
                                attrs.append(f'size="{pt}"')
                            if attrs:
                                txt = f'<font {" ".join(attrs)}>{txt}</font>'
                            if run.font and run.font.bold:
                                txt = f'<b>{txt}</b>'
                            if run.font and run.font.italic:
                                txt = f'<i>{txt}</i>'
                            rich_parts.append(txt)
                        if rich_parts:
                            p_style = ParagraphStyle(
                                name=f"SlidePara_{max_pt}",
                                parent=styles["Normal"],
                                fontSize=max_pt,
                                leading=max(14, int(max_pt * 1.28)),
                            )
                            elements.append(Paragraph("".join(rich_parts), p_style))
                            elements.append(Spacer(1, 6))
                elif getattr(shape, "has_table", False):
                    try:
                        tbl = shape.table
                        rows_data = []
                        for row in tbl.rows:
                            row_cells = []
                            for cell in row.cells:
                                cell_txt = html.escape(cell.text or "").replace("\n", "<br/>")
                                row_cells.append(Paragraph(cell_txt, styles["Normal"]))
                            rows_data.append(row_cells)
                        if rows_data:
                            col_count = max(len(r) for r in rows_data)
                            col_w = avail_w / max(col_count, 1)
                            rl_table = Table(rows_data, colWidths=[col_w] * col_count)
                            rl_table.setStyle(TableStyle([
                                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                                ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
                                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                                ("TOPPADDING", (0, 0), (-1, -1), 4),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                            ]))
                            elements.append(rl_table)
                            elements.append(Spacer(1, 8))
                    except Exception:
                        pass
                elif getattr(shape, "shape_type", None) == 13 or hasattr(shape, "image"):
                    try:
                        blob = shape.image.blob
                        pil_img = PILImage.open(io.BytesIO(blob))
                        iw, ih = pil_img.size
                        if iw > 0 and ih > 0:
                            scale = min(avail_w / iw, (avail_h * 0.65) / ih, 1.0)
                            elements.append(RLImage(io.BytesIO(blob), width=iw * scale, height=ih * scale))
                            elements.append(Spacer(1, 8))
                    except Exception:
                        pass

        if not elements:
            elements.append(Paragraph("(Empty Presentation)", styles["Normal"]))

        pdf_doc.build(elements)

    if progress_callback:
        progress_callback(4, 4, "Conversion complete!")

    return pdf_path


def excel_to_pdf(
    xlsx_path: str,
    pdf_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert Excel spreadsheet (.xlsx, .xls) to PDF.
    Uses Windows Excel COM engine if installed, or falls back to openpyxl + reportlab.
    """
    if not os.path.exists(xlsx_path):
        raise FileNotFoundError(f"Excel file not found: {xlsx_path}")

    os.makedirs(os.path.dirname(os.path.abspath(pdf_path)), exist_ok=True)

    if progress_callback:
        progress_callback(1, 4, "Preparing workbook...")

    converted = False
    try:
        import win32com.client
        import pythoncom
        pythoncom.CoInitialize()
        xl_app = win32com.client.DispatchEx("Excel.Application")
        xl_app.Visible = False
        try:
            if progress_callback:
                progress_callback(2, 4, "Exporting sheets via Excel engine...")
            wb = xl_app.Workbooks.Open(os.path.abspath(xlsx_path))
            wb.ExportAsFixedFormat(0, os.path.abspath(pdf_path))  # 0 = xlTypePDF
            wb.Close(SaveChanges=False)
            converted = True
        finally:
            xl_app.Quit()
            pythoncom.CoUninitialize()
    except Exception:
        converted = False

    if not converted:
        if progress_callback:
            progress_callback(2, 4, "Parsing worksheets...")

        import html
        import openpyxl
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib import colors

        wb = openpyxl.load_workbook(xlsx_path, data_only=True)
        page_w, page_h = landscape(letter)
        pdf_doc = SimpleDocTemplate(
            pdf_path,
            pagesize=(page_w, page_h),
            leftMargin=30,
            rightMargin=30,
            topMargin=30,
            bottomMargin=30,
        )
        avail_w = page_w - 60
        styles = getSampleStyleSheet()
        cell_style = ParagraphStyle(
            name="ExcelCell",
            parent=styles["Normal"],
            fontSize=8,
            leading=10,
        )
        elements = []

        try:
            for s_idx, sheet in enumerate(wb.worksheets):
                if s_idx > 0:
                    elements.append(PageBreak())
                elements.append(Paragraph(f"<b>Sheet: {html.escape(sheet.title)}</b>", styles["Heading2"]))
                elements.append(Spacer(1, 8))

                table_data = []
                for row in sheet.iter_rows(values_only=True):
                    if any(v is not None for v in row):
                        row_vals = [
                            Paragraph(
                                html.escape(str(v) if v is not None else "").replace("\n", "<br/>"),
                                cell_style,
                            )
                            for v in row[:12]
                        ]
                        table_data.append(row_vals)

                if table_data:
                    col_count = max(len(r) for r in table_data)
                    for r in table_data:
                        while len(r) < col_count:
                            r.append(Paragraph("", cell_style))
                    col_w = avail_w / max(col_count, 1)
                    rep_table = Table(
                        table_data,
                        colWidths=[col_w] * col_count,
                        repeatRows=1 if len(table_data) > 1 else 0,
                    )
                    rep_table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.whitesmoke),
                        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
                        ('TOPPADDING', (0, 0), (-1, -1), 3),
                        ('LEFTPADDING', (0, 0), (-1, -1), 4),
                        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ]))
                    elements.append(rep_table)
                    elements.append(Spacer(1, 14))
        finally:
            wb.close()

        if not elements:
            elements.append(Paragraph("(Empty Workbook)", styles["Normal"]))

        pdf_doc.build(elements)

    if progress_callback:
        progress_callback(4, 4, "Excel to PDF complete!")

    return pdf_path
