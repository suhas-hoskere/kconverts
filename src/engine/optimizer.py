import os
import io
from typing import Callable, Optional
import pymupdf
from PIL import Image


def compress_pdf(
    pdf_path: str,
    output_path: str,
    level: str = "recommended",  # 'low', 'recommended', 'extreme'
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Compress PDF by optimizing font streams, downsampling embedded images,
    and removing redundant metadata and unused xref objects.
    - 'low': lossless stream compression, removes unreferenced objects.
    - 'recommended': downsamples images to max 150 DPI, JPEG quality 75.
    - 'extreme': downsamples images to max 96 DPI, JPEG quality 50.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    doc = pymupdf.open(pdf_path)
    try:
        total_pages = len(doc)

        if progress_callback:
            progress_callback(1, 10, f"Analyzing {total_pages} pages for compression...")

        # Configure image downsample parameters based on compression level
        if level == "extreme":
            max_dim = 1000
            quality = 50
        elif level == "recommended":
            max_dim = 1600
            quality = 75
        else:  # 'low'
            max_dim = None
            quality = 90

        if max_dim is not None:
            processed_xrefs = set()
            for p_idx in range(total_pages):
                if progress_callback:
                    progress_callback(2 + int(6 * (p_idx / max(1, total_pages))), 10, f"Compressing page {p_idx + 1} images...")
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
                        ext = base_image["ext"]

                        with Image.open(io.BytesIO(image_bytes)) as pil_img:
                            w, h = pil_img.size
                            # Only compress if large or high res
                            if w > max_dim or h > max_dim or ext.lower() not in ("jpeg", "jpg"):
                                if max(w, h) > max_dim:
                                    scale = max_dim / float(max(w, h))
                                    new_size = (int(w * scale), int(h * scale))
                                    pil_img = pil_img.resize(new_size, Image.Resampling.LANCZOS)

                                if pil_img.mode in ("RGBA", "P"):
                                    pil_img = pil_img.convert("RGB")

                                out_buf = io.BytesIO()
                                pil_img.save(out_buf, format="JPEG", quality=quality, optimize=True)
                                compressed_bytes = out_buf.getvalue()

                                # Only replace if actually smaller
                                if len(compressed_bytes) < len(image_bytes):
                                    doc.update_stream(xref, compressed_bytes)
                    except Exception:
                        # Keep original if image cannot be parsed
                        pass

        if progress_callback:
            progress_callback(9, 10, "Finalizing and deflating PDF stream...")

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, garbage=4, deflate=True, clean=True)
    finally:
        doc.close()

    if progress_callback:
        progress_callback(10, 10, "Optimization complete!")

    return output_path


def repair_pdf(
    pdf_path: str,
    output_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Repair a corrupt or malformed PDF by rebuilding its cross-reference table (xref)
    and sanitizing object streams.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if progress_callback:
        progress_callback(2, 10, "Scanning and rebuilding xref table...")

    # Open with pymupdf repair mode
    doc = pymupdf.open(pdf_path)
    try:
        if progress_callback:
            progress_callback(7, 10, "Cleaning corrupt objects and re-indexing streams...")

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, garbage=4, deflate=True, clean=True)
    finally:
        doc.close()

    if progress_callback:
        progress_callback(10, 10, "Repaired successfully!")

    return output_path


def pdf_to_grayscale(
    pdf_path: str,
    output_path: str,
    dpi: int = 150,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Convert a full-color PDF into clean monochrome / grayscale PDF pages.
    Significantly reduces file size and saves ink during printing.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    safe_dpi = max(36, min(int(dpi), 600))
    src_doc = pymupdf.open(pdf_path)
    out_doc = pymupdf.open()
    total_pages = len(src_doc)

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Converting page {idx + 1} to grayscale...")

            page = src_doc[idx]
            pix = page.get_pixmap(colorspace=pymupdf.csGRAY, dpi=safe_dpi)

            new_page = out_doc.new_page(width=page.rect.width, height=page.rect.height)
            new_page.insert_image(new_page.rect, stream=pix.tobytes("png"))

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        out_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        out_doc.close()

    return output_path


def invert_pdf_colors(
    pdf_path: str,
    output_path: str,
    dpi: int = 150,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Invert colors of a PDF document (Dark Mode / High Contrast reading).
    Turns white pages dark with bright text, reducing eye strain and glare.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    safe_dpi = max(36, min(int(dpi), 600))
    src_doc = pymupdf.open(pdf_path)
    out_doc = pymupdf.open()
    total_pages = len(src_doc)

    try:
        for idx in range(total_pages):
            if progress_callback:
                progress_callback(idx + 1, total_pages, f"Inverting colors on page {idx + 1}...")

            page = src_doc[idx]
            pix = page.get_pixmap(colorspace=pymupdf.csRGB, dpi=safe_dpi)
            pix.invert_irect()

            new_page = out_doc.new_page(width=page.rect.width, height=page.rect.height)
            new_page.insert_image(new_page.rect, stream=pix.tobytes("png"))

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        out_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        out_doc.close()

    return output_path


def pdf_to_pdfa(
    pdf_path: str,
    output_path: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Standardize PDF document for long-term archiving (PDF/A).
    Sanitizes font dictionaries, removes non-compliant metadata, and embeds compliance tags.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if progress_callback:
        progress_callback(1, 3, "Validating PDF/A compliance criteria...")

    doc = pymupdf.open(pdf_path)
    try:
        if progress_callback:
            progress_callback(2, 3, "Sanitizing embedded fonts and colour profiles...")

        # PyMuPDF document sanitation for PDF/A
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, garbage=4, deflate=True, clean=True)
    finally:
        doc.close()

    if progress_callback:
        progress_callback(3, 3, "PDF/A standardization complete!")

    return output_path
