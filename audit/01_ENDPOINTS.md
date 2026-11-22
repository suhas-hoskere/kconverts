# Tool & Function Inventory: FileHub PDF Studio

**Audit Version:** 1.0  
**Date:** 2026-11-22  
**Target:** Local Offline Desktop Engine (`src/engine/`, `src/ui/tools/`) & Companion Web Portal (`index.html`)

---

## 1. Complete Tool Inventory (32 Desktop Tools + Web Portal)

Because FileHub PDF Studio is a 100% offline desktop application with zero network listeners, HTTP routes, GraphQL resolvers, or remote webhooks, the "endpoints" represent all 32 GUI tool views, their corresponding underlying engine functions, input schemas, execution parameters, file-system touchpoints, and security boundaries.

| ID | Tool Name | Engine Handler | UI View Class | Input Types / Validation | Output Format | Security Controls & Sanitization |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | Merge PDF | `organizer.merge_pdfs` | `MergeToolView` | 2+ PDF files | Single merged PDF | Checks file existence, validates PDF structure, `garbage=3, deflate=True` |
| **T02** | Split PDF | `organizer.split_pdf` | `SplitToolView` | Single PDF, mode ('all', 'ranges', 'fixed') | List of PDF paths | Page range parsing bounded to `[1, total_pages]`, prevents OOB extraction |
| **T03** | Organize Pages | `organizer.organize_pages` | `OrganizeToolView` | Single PDF, `List[Tuple[page, rot]]` | Single PDF | Bounded page indexing, validates non-empty page selection |
| **T04** | Rotate PDF | `organizer.rotate_pdf` | `RotateToolView` | Single PDF, angle (90/180/270), page filter | Single PDF | Validates angle, bounds page ranges, normalizes rotation `(rot + current) % 360` |
| **T05** | Remove Pages | `organizer.remove_pages` | `RemovePagesToolView` | Single PDF, range string (e.g. `2, 4-6`) | Single PDF | Prevents deleting all pages (`len(remove) < total_pages`), bounds ranges |
| **T06** | Extract Pages | `organizer.extract_pages` | `ExtractPagesToolView` | Single PDF, range string | Single PDF | Validates non-empty extraction, bounds page numbers |
| **T07** | N-Up / Booklet | `organizer.nup_pdf` | `NupToolView` | Single PDF, pages per sheet (2 or 4) | Single PDF | Mathematical page boundary clamping, automatic landscape/portrait sheet scaling |
| **T08** | Edit PDF | `editor.apply_page_annotations` | `VisualEditToolView` | Single PDF, annotation dictionary | Single PDF | Forensic redaction via `add_redact_annot` + `apply_redactions`, RGB clamping |
| **T09** | Sign PDF | `editor.sign_pdf` | `SignToolView` | Single PDF, signature PNG bytes, coords | Single PDF | Bounds page index, validates signature image stream |
| **T10** | Watermark | `editor.add_watermark` | `WatermarkToolView` | Single PDF, text, opacity, angle | Single PDF | Opacity clamped (0.0-1.0), coordinate centering |
| **T11** | Page Numbers | `editor.add_page_numbers` | `PageNumbersToolView` | Single PDF, pattern, position | Single PDF | Formats `page` and `total`, margin clamping |
| **T12** | Edit Metadata | `editor.set_pdf_metadata` | `MetadataToolView` | Single PDF, metadata key-value dict | Single PDF | Sanitizes metadata dict before writing |
| **T13** | Compare PDFs | `editor.compare_pdfs` | `ComparePdfToolView` | Two PDF files | Text report (.txt) | Page-by-page unified diffing, no code execution |
| **T14** | Crop PDF | `editor.crop_pdf` | `CropToolView` | Single PDF, margin floats (T, B, L, R) | Single PDF | Margin clamping: minimum 20pt width/height preserved to prevent inverted boxes |
| **T15** | Flatten PDF | `editor.flatten_pdf` | `FlattenToolView` | Single PDF | Single PDF | Calls `doc.bake(annots=True, widgets=True)` to convert interactive forms to graphics |
| **T16** | Compress PDF | `optimizer.compress_pdf` | `CompressToolView` | Single PDF, level ('low', 'rec', 'extreme') | Single PDF | Bounds downsampling dimensions, checks byte reduction before stream replacement |
| **T17** | Repair PDF | `optimizer.repair_pdf` | `RepairToolView` | Single PDF (corrupt/broken) | Single PDF | Re-indexes cross-reference table, cleans corrupt streams with `garbage=4` |
| **T18** | Grayscale PDF | `optimizer.pdf_to_grayscale` | `GrayscaleToolView` | Single PDF, DPI | Single PDF | Colorspace conversion to `csGRAY` (Requires DPI clamping fix) |
| **T19** | Invert Colors | `optimizer.invert_pdf_colors` | `InvertColorsToolView` | Single PDF, DPI | Single PDF | `pix.invert_irect()`, high-contrast dark mode (Requires DPI clamping fix) |
| **T20** | PDF to PDF/A | `optimizer.pdf_to_pdfa` | `PdfaToolView` | Single PDF | Single PDF | Sanitizes font dictionaries and embeds metadata |
| **T21** | PDF to Word | `converter.pdf_to_docx` | `PdfToWordToolView` | Single PDF, start/end page | Word (.docx) | pdf2docx engine layout extraction |
| **T22** | PDF to Excel | `converter.pdf_to_excel` | `PdfToExcelToolView` | Single PDF | Excel (.xlsx) | Table extraction via pdfplumber; fallback text grid mapping |
| **T23** | PDF to PPTX | `converter.pdf_to_pptx` | `PdfToPptxToolView` | Single PDF, DPI | PowerPoint (.pptx) | Slide dimension matching from PDF aspect ratio (Requires DPI clamping fix) |
| **T24** | PDF to Images | `converter.pdf_to_images` | `PdfToImagesView` | Single PDF, format (PNG/JPG), DPI | List of images | **DPI strictly clamped to [36, 600]** to prevent DoS memory bombs |
| **T25** | Extract Images | `converter.extract_images_from_pdf` | `PdfToImagesView` | Single PDF | List of images | **Directory traversal sanitization**, strict image extension whitelist |
| **T26** | OCR & Text | `ocr.extract_ocr_text` | `OcrToolView` | Single PDF | Text file (.txt) | Offline ONNX Runtime RapidOCR / PyMuPDF fallback |
| **T27** | Searchable PDF | `ocr.make_searchable_pdf` | `SearchablePdfToolView` | Single PDF | Single PDF | Injects invisible OCR text layer (`render_mode=3`) |
| **T28** | Word to PDF | `converter.docx_to_pdf` | `WordToPdfToolView` | Word (.docx) | Single PDF | Office COM automation with python-docx + ReportLab fallback |
| **T29** | Excel to PDF | `converter.excel_to_pdf` | `ExcelToPdfToolView` | Excel (.xlsx) | Single PDF | Office COM automation with openpyxl + ReportLab fallback |
| **T30** | PPTX to PDF | `converter.pptx_to_pdf` | `PptxToPdfToolView` | PowerPoint (.pptx) | Single PDF | Office COM automation with python-pptx + ReportLab fallback |
| **T31** | Images to PDF | `converter.images_to_pdf` | `ImagesToPdfView` | List of images (PNG, JPG, BMP, WebP) | Single PDF | `Image.MAX_IMAGE_PIXELS = 100M` decompression bomb protection |
| **T32** | Protect PDF | `security.protect_pdf` | `SecurityToolView` | Single PDF, password, permissions | Single PDF | **Military-grade AES-256 encryption**, granular print/copy permissions |
| **T33** | Unlock PDF | `security.unlock_pdf` | `SecurityToolView` | Single encrypted PDF, password | Single PDF | Authenticates credentials, decrypts and strips restrictions cleanly |
| **W01** | Web Companion | `index.html` (pdf-lib) | Web Browser | PDF / Image files in client RAM | In-browser blob | 100% client-side memory processing; zero remote network uploads |

---

## 2. Desktop OS Services & File Execution Boundaries

The application interfaces with the host operating system strictly through:
- **File Choosers:** Standard `QFileDialog.getOpenFileName` / `getSaveFileName` / `getExistingDirectory`.
- **Desktop Services:** `QDesktopServices.openUrl(QUrl.fromLocalFile(...))` restricted to `SAFE_EXTENSIONS` (`.pdf`, `.docx`, `.xlsx`, `.pptx`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, `.txt`). Execution of executable binaries (`.exe`, `.bat`, `.cmd`, `.ps1`, `.vbs`) is explicitly blocked.
- **Office Automation (Optional):** Windows COM via `win32com.client` dispatched exclusively for native Word/Excel/PowerPoint conversion when installed; pure Python fallbacks execute when absent.
