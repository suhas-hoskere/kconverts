import os
from typing import List, Tuple, Callable, Optional
import pymupdf  # PyMuPDF


def get_pdf_page_count(file_path: str) -> int:
    """Return total number of pages in the PDF file."""
    doc = pymupdf.open(file_path)
    count = len(doc)
    doc.close()
    return count


def render_page_thumbnail(file_path: str, page_index: int, dpi: int = 72) -> bytes:
    """Render a specific page to PNG bytes for thumbnail previews."""
    doc = pymupdf.open(file_path)
    if page_index < 0 or page_index >= len(doc):
        doc.close()
        raise IndexError(f"Page {page_index} out of range (0-{len(doc)-1})")
    page = doc[page_index]
    pix = page.get_pixmap(dpi=dpi)
    png_bytes = pix.tobytes("png")
    doc.close()
    return png_bytes


def merge_pdfs(file_paths: List[str], output_path: str, progress_callback: Optional[Callable[[int, int, str], None]] = None) -> str:
    """
    Merge multiple PDF files in the specified order into one PDF file.
    progress_callback: fn(current, total, message)
    """
    if not file_paths:
        raise ValueError("No files provided for merging.")

    merged_doc = pymupdf.open()
    total_files = len(file_paths)

    try:
        for idx, path in enumerate(file_paths):
            if not os.path.exists(path):
                raise FileNotFoundError(f"File not found: {path}")

            filename = os.path.basename(path)
            if progress_callback:
                progress_callback(idx, total_files, f"Merging {filename}...")

            src_doc = pymupdf.open(path)
            merged_doc.insert_pdf(src_doc)
            src_doc.close()

        if progress_callback:
            progress_callback(total_files, total_files, "Saving merged file...")

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        merged_doc.save(output_path, garbage=3, deflate=True)
    finally:
        merged_doc.close()

    return output_path


def parse_page_ranges(range_str: str, max_pages: int) -> List[List[int]]:
    """
    Parses a string like '1-3, 5, 7-10' into lists of 0-based page indices.
    Returns a list of page groups: e.g. [[0, 1, 2], [4], [6, 7, 8, 9]].
    Hardened against malformed inputs and DoS range attacks.
    """
    groups = []
    if not range_str or not isinstance(range_str, str):
        return groups

    max_p = max(1, int(max_pages))
    parts = [p.strip() for p in range_str.split(",") if p.strip()]
    for part in parts:
        try:
            if "-" in part:
                sub = part.split("-")
                if len(sub) != 2:
                    continue
                start = int(sub[0].strip())
                end = int(sub[1].strip())
                if start > end:
                    start, end = end, start
                start = max(1, min(start, max_p))
                end = max(1, min(end, max_p))
                groups.append(list(range(start - 1, end)))
            else:
                p = int(part)
                if 1 <= p <= max_p:
                    groups.append([p - 1])
        except (ValueError, TypeError):
            continue
    return groups


def split_pdf(
    file_path: str,
    output_dir: str,
    split_type: str = "all",  # 'all', 'ranges', 'fixed'
    page_ranges: str = "",
    fixed_size: int = 1,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> List[str]:
    """
    Split a PDF into multiple PDFs based on split_type:
    - 'all': Every page as a separate PDF
    - 'ranges': Comma separated page ranges (e.g. '1-3, 4-6')
    - 'fixed': Split into chunks of N pages
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    os.makedirs(output_dir, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    output_files = []

    src_doc = pymupdf.open(file_path)
    total_pages = len(src_doc)

    try:
        if split_type == "all":
            for i in range(total_pages):
                if progress_callback:
                    progress_callback(i + 1, total_pages, f"Extracting page {i + 1} of {total_pages}...")
                new_doc = pymupdf.open()
                new_doc.insert_pdf(src_doc, from_page=i, to_page=i)
                out_path = os.path.join(output_dir, f"{base_name}_page_{i+1:03d}.pdf")
                new_doc.save(out_path, deflate=True)
                new_doc.close()
                output_files.append(out_path)

        elif split_type == "fixed":
            step = max(1, fixed_size)
            chunks = [(i, min(i + step - 1, total_pages - 1)) for i in range(0, total_pages, step)]
            for chunk_idx, (start, end) in enumerate(chunks):
                if progress_callback:
                    progress_callback(chunk_idx + 1, len(chunks), f"Saving pages {start+1}-{end+1}...")
                new_doc = pymupdf.open()
                new_doc.insert_pdf(src_doc, from_page=start, to_page=end)
                out_path = os.path.join(output_dir, f"{base_name}_part_{chunk_idx+1:03d}_pages_{start+1}-{end+1}.pdf")
                new_doc.save(out_path, deflate=True)
                new_doc.close()
                output_files.append(out_path)

        elif split_type == "ranges":
            groups = parse_page_ranges(page_ranges, total_pages)
            if not groups:
                raise ValueError("No valid page ranges specified.")
            for group_idx, pages in enumerate(groups):
                if progress_callback:
                    progress_callback(group_idx + 1, len(groups), f"Extracting range {group_idx + 1}...")
                new_doc = pymupdf.open()
                for p in pages:
                    new_doc.insert_pdf(src_doc, from_page=p, to_page=p)
                p_desc = f"{pages[0]+1}-{pages[-1]+1}" if len(pages) > 1 else f"{pages[0]+1}"
                out_path = os.path.join(output_dir, f"{base_name}_range_{p_desc}.pdf")
                new_doc.save(out_path, deflate=True)
                new_doc.close()
                output_files.append(out_path)
    finally:
        src_doc.close()

    return output_files


def rotate_pdf(
    file_path: str,
    output_path: str,
    rotation: int = 90,  # 90, 180, 270
    pages_to_rotate: str = "all",  # 'all', 'even', 'odd', or '1,3,5'
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """Rotate specified pages of a PDF by a given angle in clockwise direction."""
    doc = pymupdf.open(file_path)
    total_pages = len(doc)

    try:
        if pages_to_rotate == "all":
            target_indices = set(range(total_pages))
        elif pages_to_rotate == "even":
            target_indices = {i for i in range(total_pages) if (i + 1) % 2 == 0}
        elif pages_to_rotate == "odd":
            target_indices = {i for i in range(total_pages) if (i + 1) % 2 != 0}
        else:
            groups = parse_page_ranges(pages_to_rotate, total_pages)
            target_indices = {idx for g in groups for idx in g}

        for idx, page_num in enumerate(target_indices):
            if progress_callback:
                progress_callback(idx + 1, len(target_indices), f"Rotating page {page_num + 1}...")
            page = doc[page_num]
            current_rot = page.rotation
            page.set_rotation((current_rot + rotation) % 360)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(output_path, deflate=True)
    finally:
        doc.close()

    return output_path


def organize_pages(
    file_path: str,
    output_path: str,
    page_order_rotations: List[Tuple[int, int]],  # [(src_page_idx, rotation_addition), ...]
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Reorder, delete (by exclusion), and individually rotate pages.
    page_order_rotations: list of (0-based_src_page_index, degrees_to_add)
    """
    if not page_order_rotations:
        raise ValueError("No pages selected in output.")

    src_doc = pymupdf.open(file_path)
    new_doc = pymupdf.open()
    total = len(page_order_rotations)

    try:
        for new_idx, (src_page_idx, rot_add) in enumerate(page_order_rotations):
            if progress_callback:
                progress_callback(new_idx + 1, total, f"Assembling page {new_idx + 1}...")
            new_doc.insert_pdf(src_doc, from_page=src_page_idx, to_page=src_page_idx)
            if rot_add != 0:
                inserted_page = new_doc[-1]
                inserted_page.set_rotation((inserted_page.rotation + rot_add) % 360)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        new_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        new_doc.close()

    return output_path


def remove_pages(
    file_path: str,
    output_path: str,
    pages_to_remove: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Remove specified pages or ranges (e.g. '1, 3-5, 8') from a PDF document.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    src_doc = pymupdf.open(file_path)
    total_pages = len(src_doc)

    groups = parse_page_ranges(pages_to_remove, total_pages)
    remove_set = {idx for g in groups for idx in g}

    if len(remove_set) >= total_pages:
        src_doc.close()
        raise ValueError("Cannot remove all pages from document. Keep at least one page.")

    keep_indices = [i for i in range(total_pages) if i not in remove_set]

    new_doc = pymupdf.open()
    try:
        for idx, p_idx in enumerate(keep_indices):
            if progress_callback:
                progress_callback(idx + 1, len(keep_indices), f"Preserving page {p_idx + 1}...")
            new_doc.insert_pdf(src_doc, from_page=p_idx, to_page=p_idx)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        new_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        new_doc.close()

    return output_path


def extract_pages(
    file_path: str,
    output_path: str,
    pages_to_extract: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Extract specific pages or page ranges (e.g. '1-3, 5, 8') into a new consolidated PDF.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    src_doc = pymupdf.open(file_path)
    total_pages = len(src_doc)

    groups = parse_page_ranges(pages_to_extract, total_pages)
    target_indices = [idx for g in groups for idx in g]

    if not target_indices:
        src_doc.close()
        raise ValueError("No valid pages specified for extraction.")

    new_doc = pymupdf.open()
    try:
        for idx, p_idx in enumerate(target_indices):
            if progress_callback:
                progress_callback(idx + 1, len(target_indices), f"Extracting page {p_idx + 1}...")
            new_doc.insert_pdf(src_doc, from_page=p_idx, to_page=p_idx)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        new_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        new_doc.close()

    return output_path


def nup_pdf(
    file_path: str,
    output_path: str,
    pages_per_sheet: int = 2,  # 2, 4
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Combine multiple pages per sheet (2-Up or 4-Up) for handouts or study booklets.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    src_doc = pymupdf.open(file_path)
    total_pages = len(src_doc)
    out_doc = pymupdf.open()

    margin = 18.0

    try:
        if pages_per_sheet == 2:
            # 2 pages side-by-side in Landscape orientation (A4 Landscape: 842 x 595)
            sheet_w, sheet_h = 842.0, 595.0
            half_w = sheet_w / 2.0
            rects = [
                pymupdf.Rect(margin, margin, half_w - margin / 2.0, sheet_h - margin),
                pymupdf.Rect(half_w + margin / 2.0, margin, sheet_w - margin, sheet_h - margin)
            ]
            step = 2
        else:  # 4 pages in Portrait (2x2 grid on A4 Portrait: 595 x 842)
            sheet_w, sheet_h = 595.0, 842.0
            half_w = sheet_w / 2.0
            half_h = sheet_h / 2.0
            rects = [
                pymupdf.Rect(margin, margin, half_w - margin / 2.0, half_h - margin / 2.0),
                pymupdf.Rect(half_w + margin / 2.0, margin, sheet_w - margin, half_h - margin / 2.0),
                pymupdf.Rect(margin, half_h + margin / 2.0, half_w - margin / 2.0, sheet_h - margin),
                pymupdf.Rect(half_w + margin / 2.0, half_h + margin / 2.0, sheet_w - margin, sheet_h - margin),
            ]
            step = 4

        sheets_count = (total_pages + step - 1) // step

        for s_idx in range(sheets_count):
            if progress_callback:
                progress_callback(s_idx + 1, sheets_count, f"Composing sheet {s_idx + 1} of {sheets_count}...")

            sheet = out_doc.new_page(width=sheet_w, height=sheet_h)
            for r_idx in range(step):
                src_page_idx = s_idx * step + r_idx
                if src_page_idx < total_pages:
                    sheet.show_pdf_page(rects[r_idx], src_doc, src_page_idx)

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        out_doc.save(output_path, deflate=True)
    finally:
        src_doc.close()
        out_doc.close()

    return output_path
