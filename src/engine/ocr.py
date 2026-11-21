import os
import io
from typing import Callable, Optional
import pymupdf
from PIL import Image


def extract_ocr_text(
    pdf_path: str,
    output_txt_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Perform local offline OCR on PDF pages using RapidOCR (ONNX Runtime engine)
    or PyMuPDF OCR / text extraction engine.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    all_text = []

    # Try initializing RapidOCR
    ocr_engine = None
    try:
        from rapidocr_onnxruntime import RapidOCR
        ocr_engine = RapidOCR()
    except Exception:
        ocr_engine = None

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Running OCR on page {idx + 1} of {total_pages}...")

            page = doc[idx]
            page_text = ""

            # If rapidocr is available, render page to image and run OCR
            if ocr_engine is not None:
                pix = page.get_pixmap(dpi=150)
                img_data = pix.tobytes("png")
                result, _ = ocr_engine(img_data)
                if result:
                    lines = [line[1] for line in result]
                    page_text = "\n".join(lines)

            # If OCR yielded no text or engine unavailable, fallback to PyMuPDF's layout extraction
            if not page_text.strip():
                page_text = page.get_text("text")

            all_text.append(f"--- [PAGE {idx + 1}] ---\n\n{page_text}\n")

        os.makedirs(os.path.dirname(os.path.abspath(output_txt_path)), exist_ok=True)
        with open(output_txt_path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_text))
    finally:
        doc.close()

    return output_txt_path
