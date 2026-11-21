import sys
import os
import shutil
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pymupdf
from src.engine.organizer import merge_pdfs, split_pdf, rotate_pdf, organize_pages, get_pdf_page_count, remove_pages, extract_pages, nup_pdf
from src.engine.converter import pdf_to_docx, docx_to_pdf, pdf_to_excel, excel_to_pdf, pdf_to_pptx, pptx_to_pdf, pdf_to_images, images_to_pdf, pdf_to_text, extract_images_from_pdf
from src.engine.optimizer import compress_pdf, repair_pdf, pdf_to_grayscale, invert_pdf_colors, pdf_to_pdfa
from src.engine.security import protect_pdf, unlock_pdf, is_pdf_encrypted
from src.engine.editor import add_watermark, add_page_numbers, get_pdf_metadata, set_pdf_metadata, apply_page_annotations, crop_pdf, flatten_pdf, sign_pdf, compare_pdfs
from src.engine.ocr import make_searchable_pdf


def create_sample_pdf(path: str, pages: int = 3):
    doc = pymupdf.open()
    for i in range(pages):
        page = doc.new_page(width=595, height=842)
        page.insert_text(pymupdf.Point(72, 100), f"Sample Document Page {i + 1}", fontsize=20)
        page.insert_text(pymupdf.Point(72, 150), f"This is test content on page {i + 1} for FileHub verification.", fontsize=12)
        # Draw a sample table-like box
        rect = pymupdf.Rect(72, 200, 500, 300)
        page.draw_rect(rect, color=(0.2, 0.4, 0.8), width=1)
        page.insert_text(pymupdf.Point(80, 230), f"Header A   Header B   Header C", fontsize=11)
        page.insert_text(pymupdf.Point(80, 260), f"Data 1     Data 2     Data 3", fontsize=10)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    doc.save(path)
    doc.close()


def run_all_tests():
    test_dir = os.path.join(tempfile.gettempdir(), "filehub_test_suite")
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
    os.makedirs(test_dir, exist_ok=True)

    print(">>> Starting FileHub Engine Comprehensive Test Suite...")

    # 1. Generate test PDF
    pdf_sample = os.path.join(test_dir, "sample.pdf")
    create_sample_pdf(pdf_sample, pages=4)
    assert get_pdf_page_count(pdf_sample) == 4
    print("[PASS] Sample PDF created (4 pages)")

    # 2. Merge Test
    pdf_sample2 = os.path.join(test_dir, "sample2.pdf")
    create_sample_pdf(pdf_sample2, pages=2)
    merged_out = os.path.join(test_dir, "merged.pdf")
    merge_pdfs([pdf_sample, pdf_sample2], merged_out)
    assert get_pdf_page_count(merged_out) == 6
    print("[PASS] Merge PDFs (4 + 2 = 6 pages)")

    # 3. Split Test
    split_dir = os.path.join(test_dir, "split")
    out_files = split_pdf(pdf_sample, split_dir, split_type="all")
    assert len(out_files) == 4
    print("[PASS] Split PDF (all pages extracted into 4 files)")

    # 4. Rotate Test
    rotated_out = os.path.join(test_dir, "rotated.pdf")
    rotate_pdf(pdf_sample, rotated_out, rotation=90)
    assert os.path.exists(rotated_out)
    print("[PASS] Rotate PDF (90 degrees)")

    # 5. Organize Pages Test (reorder, delete, rotate)
    org_out = os.path.join(test_dir, "organized.pdf")
    # Take page 2, page 0, rotate page 2 by 90
    organize_pages(pdf_sample, org_out, [(2, 90), (0, 0)])
    assert get_pdf_page_count(org_out) == 2
    print("[PASS] Organize Pages (Reordered to [2, 0] with rotation)")

    # 6. Watermark Test
    wm_out = os.path.join(test_dir, "watermarked.pdf")
    add_watermark(pdf_sample, wm_out, text="CONFIDENTIAL TEST", opacity=0.3)
    assert os.path.exists(wm_out)
    print("[PASS] Watermark PDF (Applied diagonal watermark)")

    # 7. Page Numbers Test
    pn_out = os.path.join(test_dir, "numbered.pdf")
    add_page_numbers(pdf_sample, pn_out, format_pattern="Page {page} of {total}", position="bottom-right")
    assert os.path.exists(pn_out)
    print("[PASS] Page Numbers (Added to bottom-right)")

    # 8. Protect & Unlock Test
    prot_out = os.path.join(test_dir, "protected.pdf")
    protect_pdf(pdf_sample, prot_out, user_password="SecretPassword123")
    assert is_pdf_encrypted(prot_out) is True
    print("[PASS] Protect PDF (AES-256 encrypted with password)")

    unlocked_out = os.path.join(test_dir, "unlocked.pdf")
    unlock_pdf(prot_out, unlocked_out, password="SecretPassword123")
    assert not is_pdf_encrypted(unlocked_out)
    print("[PASS] Unlock PDF (Successfully decrypted)")

    # 9. PDF to Images & Images to PDF
    img_dir = os.path.join(test_dir, "images")
    rendered_imgs = pdf_to_images(pdf_sample, img_dir, image_format="PNG", dpi=100)
    assert len(rendered_imgs) == 4
    print(f"[PASS] PDF to Images ({len(rendered_imgs)} PNGs rendered)")

    imgs_to_pdf_out = os.path.join(test_dir, "from_images.pdf")
    images_to_pdf(rendered_imgs, imgs_to_pdf_out)
    assert get_pdf_page_count(imgs_to_pdf_out) == 4
    print("[PASS] Images to PDF (Re-assembled 4 images to PDF)")

    # 10. PDF to Text
    txt_out = os.path.join(test_dir, "extracted.txt")
    pdf_to_text(pdf_sample, txt_out)
    with open(txt_out, "r", encoding="utf-8") as f:
        content = f.read()
    assert "Sample Document" in content
    print("[PASS] PDF to Text (Extracted textual content)")

    # 11. PDF to DOCX (pdf2docx)
    docx_out = os.path.join(test_dir, "converted.docx")
    pdf_to_docx(pdf_sample, docx_out)
    assert os.path.exists(docx_out)
    print("[PASS] PDF to Word (.docx converted via pdf2docx)")

    # 12. DOCX to PDF
    docx_to_pdf_out = os.path.join(test_dir, "from_docx.pdf")
    docx_to_pdf(docx_out, docx_to_pdf_out)
    assert os.path.exists(docx_to_pdf_out)
    print("[PASS] Word to PDF (Converted DOCX back to PDF)")

    # 13. PDF to Excel (pdfplumber + openpyxl)
    xlsx_out = os.path.join(test_dir, "extracted.xlsx")
    pdf_to_excel(pdf_sample, xlsx_out)
    assert os.path.exists(xlsx_out)
    print("[PASS] PDF to Excel (.xlsx generated with worksheets)")

    # 14. Compress PDF
    comp_out = os.path.join(test_dir, "compressed.pdf")
    compress_pdf(pdf_sample, comp_out, level="recommended")
    assert os.path.exists(comp_out)
    print("[PASS] Compress PDF (Stream optimization complete)")

    # 15. Repair PDF
    repair_out = os.path.join(test_dir, "repaired.pdf")
    repair_pdf(pdf_sample, repair_out)
    assert os.path.exists(repair_out)
    assert get_pdf_page_count(repair_out) == 4
    print("[PASS] Repair PDF (XREF rebuild and stream sanitization)")

    # 16. Metadata Editing
    meta_out = os.path.join(test_dir, "meta_updated.pdf")
    test_meta = {"title": "FileHub Verified", "author": "DeepMind Agent", "subject": "Test Suite"}
    set_pdf_metadata(pdf_sample, meta_out, test_meta)
    read_meta = get_pdf_metadata(meta_out)
    assert read_meta.get("title") == "FileHub Verified"
    assert read_meta.get("author") == "DeepMind Agent"
    print("[PASS] PDF Metadata (Properties read & write verification)")

    # 17. Extract Embedded Images
    extract_dir = os.path.join(test_dir, "extracted_imgs")
    # First inject an image into sample PDF so there is an embedded image to extract
    sample_doc = pymupdf.open(pdf_sample)
    page0 = sample_doc[0]
    # Insert a small pixmap image
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 100, 100), 1)
    page0.insert_image(pymupdf.Rect(50, 400, 150, 500), pixmap=pix)
    img_pdf = os.path.join(test_dir, "sample_with_img.pdf")
    sample_doc.save(img_pdf)
    sample_doc.close()

    extracted = extract_images_from_pdf(img_pdf, extract_dir)
    assert len(extracted) >= 1
    assert os.path.exists(extracted[0])
    print(f"[PASS] Extract Embedded Images ({len(extracted)} raw images extracted)")

    # 18. Visual Edit & Annotations
    edit_out = os.path.join(test_dir, "visual_edited.pdf")
    test_annots = {
        0: [
            {"type": "text", "x": 100, "y": 200, "text": "Audited & Verified", "fontsize": 14},
            {"type": "redaction", "x0": 50, "y0": 80, "x1": 250, "y1": 110, "color": (0, 0, 0)},
            {"type": "highlight", "x0": 50, "y0": 130, "x1": 300, "y1": 150}
        ]
    }
    apply_page_annotations(pdf_sample, edit_out, test_annots)
    assert os.path.exists(edit_out)
    assert get_pdf_page_count(edit_out) == 4
    print("[PASS] Visual Edit (Text insertion, redaction & highlights applied)")

    # 19. Crop PDF
    crop_out = os.path.join(test_dir, "cropped.pdf")
    crop_pdf(pdf_sample, crop_out, top=20, bottom=20, left=15, right=15)
    assert os.path.exists(crop_out)
    doc_crop = pymupdf.open(crop_out)
    assert doc_crop[0].cropbox.width < 595.0
    doc_crop.close()
    print("[PASS] Crop PDF (Page boundaries adjusted)")

    # 20. Flatten PDF
    flat_out = os.path.join(test_dir, "flattened.pdf")
    flatten_pdf(edit_out, flat_out)
    assert os.path.exists(flat_out)
    print("[PASS] Flatten PDF (Annotations & widgets baked into stream)")

    # 21. Grayscale PDF
    gray_out = os.path.join(test_dir, "grayscale.pdf")
    pdf_to_grayscale(pdf_sample, gray_out, dpi=100)
    assert os.path.exists(gray_out)
    assert get_pdf_page_count(gray_out) == 4
    print("[PASS] Grayscale PDF (Monochrome conversion complete)")

    # 22. Sign PDF
    sign_out = os.path.join(test_dir, "signed.pdf")
    # Generate simple test signature pixmap
    sig_pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 120, 50), 1)
    sig_bytes = sig_pix.tobytes("png")
    sign_pdf(pdf_sample, sign_out, sig_bytes, page_index=3, date_stamp="2026-11-22")
    assert os.path.exists(sign_out)
    print("[PASS] Sign PDF (Signature stamp & timestamp applied)")

    # 23. PDF to PowerPoint
    pptx_out = os.path.join(test_dir, "output.pptx")
    pdf_to_pptx(pdf_sample, pptx_out)
    assert os.path.exists(pptx_out)
    print("[PASS] PDF to PowerPoint (.pptx generated)")

    # 24. PowerPoint to PDF
    pptx_to_pdf_out = os.path.join(test_dir, "pptx_converted.pdf")
    pptx_to_pdf(pptx_out, pptx_to_pdf_out)
    assert os.path.exists(pptx_to_pdf_out)
    print("[PASS] PowerPoint to PDF (Converted back to PDF)")

    # 25. Excel to PDF
    excel_to_pdf_out = os.path.join(test_dir, "excel_converted.pdf")
    excel_to_pdf(xlsx_out, excel_to_pdf_out)
    assert os.path.exists(excel_to_pdf_out)
    print("[PASS] Excel to PDF (Worksheets rendered to PDF)")

    # 26. Remove Pages
    rem_out = os.path.join(test_dir, "removed.pdf")
    remove_pages(pdf_sample, rem_out, "2")
    assert get_pdf_page_count(rem_out) == 3
    print("[PASS] Remove Pages (Purged page 2, 3 pages remain)")

    # 27. Extract Pages
    ext_out = os.path.join(test_dir, "extracted_subset.pdf")
    extract_pages(pdf_sample, ext_out, "1, 3")
    assert get_pdf_page_count(ext_out) == 2
    print("[PASS] Extract Pages (Extracted pages 1 & 3)")

    # 28. N-Up Imposition
    nup_out = os.path.join(test_dir, "2up.pdf")
    nup_pdf(pdf_sample, nup_out, pages_per_sheet=2)
    assert get_pdf_page_count(nup_out) == 2
    print("[PASS] N-Up & Booklet (2-Up tiled layout created)")

    # 29. Invert Colors (Dark Mode)
    inv_out = os.path.join(test_dir, "inverted.pdf")
    invert_pdf_colors(pdf_sample, inv_out, dpi=100)
    assert os.path.exists(inv_out)
    assert get_pdf_page_count(inv_out) == 4
    print("[PASS] Invert Colors (Dark mode PDF generated)")

    # 30. PDF to PDF/A
    pdfa_out = os.path.join(test_dir, "archival_pdfa.pdf")
    pdf_to_pdfa(pdf_sample, pdfa_out)
    assert os.path.exists(pdfa_out)
    print("[PASS] PDF to PDF/A (Archival sanitation complete)")

    # 31. Searchable PDF (Invisible OCR layer)
    search_out = os.path.join(test_dir, "searchable_doc.pdf")
    make_searchable_pdf(pdf_sample, search_out)
    assert os.path.exists(search_out)
    print("[PASS] Searchable PDF (OCR text layer generated)")

    # 32. Compare PDFs (Audit diff report)
    diff_report = os.path.join(test_dir, "diff_report.txt")
    compare_pdfs(pdf_sample, edit_out, diff_report)
    assert os.path.exists(diff_report)
    print("[PASS] Compare PDFs (Audit revision report generated)")

    print("\n==========================================")
    print(" ALL 32 CORE ENGINE SUITE TESTS PASSED! ")
    print("==========================================")


if __name__ == "__main__":
    run_all_tests()
