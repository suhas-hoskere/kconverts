import os
import pymupdf
from PIL import Image, ImageDraw

def create_master_test_pdf():
    output_dir = os.path.abspath("audit/live_engine_verification")
    os.makedirs(output_dir, exist_ok=True)
    doc_path = os.path.join(output_dir, "master_test_document.pdf")

    doc = pymupdf.open()

    # --- Page 1: Cover Page ---
    page1 = doc.new_page(width=595, height=842) # A4
    page1.draw_rect(pymupdf.Rect(0, 0, 595, 120), color=None, fill=(0.05, 0.05, 0.07))
    page1.insert_text(pymupdf.Point(50, 70), "FILEHUB ENTERPRISE AUDIT", fontsize=24, color=(1, 1, 1), fontname="helv")
    page1.insert_text(pymupdf.Point(50, 95), "Comprehensive System & Document Validation Suite", fontsize=12, color=(0.7, 0.7, 0.7), fontname="helv")

    # Sample chart image
    img_path = os.path.join(output_dir, "sample_chart.png")
    im = Image.new("RGB", (400, 250), color=(240, 243, 246))
    draw = ImageDraw.Draw(im)
    draw.rectangle([20, 20, 380, 230], outline=(180, 190, 200), width=2)
    bars = [
        (40, 150, 80, 210, (52, 152, 219)),
        (100, 110, 140, 210, (46, 204, 113)),
        (160, 80, 200, 210, (155, 89, 182)),
        (220, 130, 260, 210, (230, 126, 34)),
        (280, 60, 320, 210, (231, 76, 60))
    ]
    for b in bars:
        draw.rectangle([b[0], b[1], b[2], b[3]], fill=b[4])
    draw.text((120, 30), "Performance Benchmarks 2026", fill=(30, 30, 30))
    im.save(img_path)

    page1.insert_image(pymupdf.Rect(97, 240, 497, 490), filename=img_path)
    page1.insert_text(pymupdf.Point(50, 600), "Document ID: AUD-2026-X889", fontsize=11, color=(0.3, 0.3, 0.3), fontname="helv")
    page1.insert_text(pymupdf.Point(50, 620), "Date: November 2026", fontsize=11, color=(0.3, 0.3, 0.3), fontname="helv")
    page1.insert_text(pymupdf.Point(50, 640), "Security Clearance: Highly Confidential", fontsize=11, color=(0.8, 0.1, 0.1), fontname="helv")

    # --- Page 2: Executive Summary ---
    page2 = doc.new_page(width=595, height=842)
    page2.insert_text(pymupdf.Point(50, 60), "1. Executive Summary", fontsize=18, color=(0.1, 0.1, 0.1), fontname="helv")
    summary_text = (
        "This audit document validates the end-to-end functionality of FileHub PDF Studio.\n"
        "All conversions, page manipulations, and cryptographic operations execute locally on the device.\n"
        "Zero bytes of data leave the host operating system, establishing sovereign privacy.\n\n"
        "Key Focus Areas:\n"
        "- Offline neural OCR and searchable PDF reconstruction\n"
        "- High-fidelity conversion between DOCX, XLSX, PPTX, and PDF formats\n"
        "- Stream compression, dead-object deduplication, and XREF recovery\n"
        "- AES-256 standard cryptographic encryption and permission gating\n"
        "- True physical redaction with character descriptor sanitization\n"
    )
    page2.insert_textbox(pymupdf.Rect(50, 80, 545, 300), summary_text, fontsize=11, color=(0.2, 0.2, 0.2), fontname="helv")

    # --- Page 3: Financial & Metrics Table ---
    page3 = doc.new_page(width=595, height=842)
    page3.insert_text(pymupdf.Point(50, 60), "2. Quarterly Financial Metrics (Q1-Q4)", fontsize=18, color=(0.1, 0.1, 0.1), fontname="helv")
    headers = ["Quarter", "Revenue ($M)", "Expenses ($M)", "Net Profit ($M)", "Margin (%)"]
    col_x = [50, 150, 250, 360, 470, 545]
    y_start = 90
    row_h = 28

    page3.draw_rect(pymupdf.Rect(col_x[0], y_start, col_x[-1], y_start + row_h), color=(0.7, 0.7, 0.7), fill=(0.92, 0.94, 0.96))
    for i, h in enumerate(headers):
        page3.insert_text(pymupdf.Point(col_x[i] + 8, y_start + 18), h, fontsize=10, color=(0.1, 0.1, 0.1), fontname="helv")

    rows = [
        ["Q1 2026", "142.50", "88.20", "54.30", "38.1%"],
        ["Q2 2026", "168.90", "95.40", "73.50", "43.5%"],
        ["Q3 2026", "195.20", "102.10", "93.10", "47.7%"],
        ["Q4 2026", "230.80", "115.60", "115.20", "49.9%"],
        ["Total",   "737.40", "401.30", "336.10", "45.6%"],
    ]
    for r_idx, row in enumerate(rows):
        curr_y = y_start + (r_idx + 1) * row_h
        fill = (0.97, 0.98, 0.99) if r_idx % 2 == 0 else (1.0, 1.0, 1.0)
        page3.draw_rect(pymupdf.Rect(col_x[0], curr_y, col_x[-1], curr_y + row_h), color=(0.85, 0.85, 0.85), fill=fill)
        for c_idx, val in enumerate(row):
            page3.insert_text(pymupdf.Point(col_x[c_idx] + 8, curr_y + 18), val, fontsize=10, color=(0.15, 0.15, 0.15), fontname="helv")

    # --- Page 4: Technical Architecture ---
    page4 = doc.new_page(width=595, height=842)
    page4.insert_text(pymupdf.Point(50, 60), "3. Engine Architecture & Verification Parameters", fontsize=18, color=(0.1, 0.1, 0.1), fontname="helv")
    arch_text = (
        "Architecture Guidelines:\n"
        "1. Organizer Module:\n"
        "   - Pages can be extracted, merged, split, rotated in increments of 90 degrees.\n"
        "   - Crop boundaries adjust visible media/crop box without raster downscaling.\n\n"
        "2. Converter Module:\n"
        "   - DOCX generation uses layout reconstruction, table detection, and paragraph flow.\n"
        "   - Excel export extracts geometric tabular cells into standard worksheets.\n"
        "   - PowerPoint decks preserve multi-slide aspect ratio and image bounds.\n\n"
        "3. Optimization Pipeline:\n"
        "   - Flattens interactive annotations and form widgets into static content streams.\n"
        "   - Removes unused objects, unreferenced fonts, and cleans xref tables.\n"
        "   - Inverts color curves for dark mode night reading and paper saving."
    )
    page4.insert_textbox(pymupdf.Rect(50, 90, 545, 450), arch_text, fontsize=11, color=(0.2, 0.2, 0.2), fontname="helv")

    # --- Page 5: Verification Checklist & Target ---
    page5 = doc.new_page(width=595, height=842)
    page5.insert_text(pymupdf.Point(50, 60), "4. Verification Checklist & OCR Target", fontsize=18, color=(0.1, 0.1, 0.1), fontname="helv")
    page5.insert_text(pymupdf.Point(50, 100), "Scanned Text Simulation (Target for OCR & Searchable PDF):", fontsize=12, color=(0.1, 0.1, 0.1), fontname="helv")
    page5.insert_textbox(pymupdf.Rect(50, 120, 545, 260),
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG.\n"
        "Quantum cryptography provides provably secure communications based on the laws of physics.\n"
        "Serial Number: SN-99882211-ALPHA-BRAVO-CHARLIE\n"
        "Checksum: 0xDEADBEEFCAFEBAFE\n", fontsize=11, color=(0.2, 0.2, 0.2), fontname="helv")

    # --- Page 6: Sign-off & Legal Disclaimers ---
    page6 = doc.new_page(width=595, height=842)
    page6.insert_text(pymupdf.Point(50, 60), "5. Sign-off & Formal Approval", fontsize=18, color=(0.1, 0.1, 0.1), fontname="helv")
    page6.insert_text(pymupdf.Point(50, 120), "Authorized Signature:", fontsize=12, color=(0.2, 0.2, 0.2), fontname="helv")
    page6.draw_line(pymupdf.Point(50, 200), pymupdf.Point(280, 200), color=(0.4, 0.4, 0.4), width=1.5)
    page6.insert_text(pymupdf.Point(50, 220), "Chief Verification Engineer: Dr. Marcus Vance", fontsize=10, color=(0.4, 0.4, 0.4), fontname="helv")
    page6.insert_text(pymupdf.Point(50, 235), "Date: November 27, 2026", fontsize=10, color=(0.4, 0.4, 0.4), fontname="helv")

    doc.set_metadata({
        "title": "Annual Financial & Technical Audit Report 2026",
        "author": "FileHub Research Group",
        "subject": "Enterprise Verification Document",
        "keywords": "audit, financial, security, ocr, pdf"
    })
    doc.save(doc_path)
    doc.close()

    size = os.path.getsize(doc_path)
    print(f"Master test PDF created successfully: {doc_path} ({size} bytes, 6 pages)")
    return doc_path

if __name__ == "__main__":
    create_master_test_pdf()
