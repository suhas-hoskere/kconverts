"""
PDF Processing Engine Modules for FileHub
"""
from .organizer import (
    merge_pdfs, split_pdf, rotate_pdf, organize_pages,
    get_pdf_page_count, render_page_thumbnail, parse_page_ranges,
    remove_pages, extract_pages, nup_pdf
)
from .converter import (
    pdf_to_docx, docx_to_pdf, pdf_to_excel, excel_to_pdf,
    pdf_to_pptx, pptx_to_pdf,
    pdf_to_images, images_to_pdf, pdf_to_text, extract_images_from_pdf
)
from .ocr import extract_ocr_text, make_searchable_pdf
from .optimizer import (
    compress_pdf, repair_pdf, pdf_to_grayscale,
    invert_pdf_colors, pdf_to_pdfa
)
from .security import protect_pdf, unlock_pdf, is_pdf_encrypted
from .editor import (
    add_watermark, add_page_numbers, get_pdf_metadata, set_pdf_metadata,
    apply_page_annotations, crop_pdf, flatten_pdf, sign_pdf, compare_pdfs
)
