import os
from typing import Dict, Callable, Optional, Tuple
import pymupdf


def add_watermark(
    pdf_path: str,
    output_path: str,
    text: str = "CONFIDENTIAL",
    font_size: float = 46.0,
    opacity: float = 0.25,
    rotation: float = 45.0,
    color: Tuple[float, float, float] = (0.5, 0.5, 0.5),  # RGB (0-1)
    pages: str = "all",
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Apply a stylish diagonal text watermark across pages of a PDF.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Watermarking page {idx + 1}...")

            page = doc[idx]
            rect = page.rect
            cx = (rect.x0 + rect.x1) / 2.0
            cy = (rect.y0 + rect.y1) / 2.0

            point = pymupdf.Point(cx - (len(text) * font_size * 0.25), cy)
            
            # Draw semi-transparent watermark text with arbitrary rotation
            page.insert_text(
                point,
                text,
                fontsize=font_size,
                fontname="helv",
                color=color,
                morph=(point, pymupdf.Matrix(rotation)),
                fill_opacity=opacity
            )

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, deflate=True)
    finally:
        doc.close()

    return output_path


def add_page_numbers(
    pdf_path: str,
    output_path: str,
    format_pattern: str = "Page {page} of {total}",
    position: str = "bottom-center",  # 'bottom-left', 'bottom-center', 'bottom-right', 'top-left', 'top-center', 'top-right'
    start_number: int = 1,
    font_size: float = 10.0,
    margin: float = 36.0,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Add customizable page numbers across all pages of a PDF.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Numbering page {idx + 1}...")

            page = doc[idx]
            rect = page.rect
            current_num = start_number + idx
            label = format_pattern.replace("{page}", str(current_num)).replace("{total}", str(total_pages))

            # Calculate coordinates based on position
            if position == "bottom-center":
                x = (rect.x0 + rect.x1) / 2.0 - (len(label) * font_size * 0.25)
                y = rect.y1 - margin
            elif position == "bottom-right":
                x = rect.x1 - margin - (len(label) * font_size * 0.5)
                y = rect.y1 - margin
            elif position == "bottom-left":
                x = rect.x0 + margin
                y = rect.y1 - margin
            elif position == "top-center":
                x = (rect.x0 + rect.x1) / 2.0 - (len(label) * font_size * 0.25)
                y = rect.y0 + margin
            elif position == "top-right":
                x = rect.x1 - margin - (len(label) * font_size * 0.5)
                y = rect.y0 + margin
            else:  # 'top-left'
                x = rect.x0 + margin
                y = rect.y0 + margin

            page.insert_text(
                pymupdf.Point(x, y),
                label,
                fontsize=font_size,
                fontname="helv",
                color=(0.3, 0.3, 0.3)
            )

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, deflate=True)
    finally:
        doc.close()

    return output_path


def get_pdf_metadata(pdf_path: str) -> Dict[str, str]:
    """Retrieve document metadata (title, author, subject, keywords, etc.)."""
    doc = pymupdf.open(pdf_path)
    meta = dict(doc.metadata) if doc.metadata else {}
    doc.close()
    return meta


def set_pdf_metadata(
    pdf_path: str,
    output_path: str,
    metadata: Dict[str, str],
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """Update PDF metadata fields."""
    if progress_callback:
        progress_callback(1, 2, "Reading and updating metadata...")

    doc = pymupdf.open(pdf_path)
    doc.set_metadata(metadata)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    doc.save(output_path, deflate=True)
    doc.close()

    if progress_callback:
        progress_callback(2, 2, "Metadata updated successfully!")

    return output_path
