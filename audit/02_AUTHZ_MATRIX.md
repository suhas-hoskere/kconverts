# Local Security & Input Boundary Test Matrix: FileHub PDF Studio

**Audit Version:** 1.0  
**Date:** 2026-11-22  
**Target:** Local Execution Boundaries & Desktop Sandboxing

---

## 1. Local Privilege & Execution Boundary Matrix

Because FileHub PDF Studio is a standalone desktop application with no network server, multi-tenant database, or remote role-based access control, the authorization matrix evaluates **local privilege boundaries, file sandboxing, path traversal restrictions, and adversarial input handling**.

| Vector / Boundary Check | Target Component | Injected Input / Action | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Path Traversal in Image Extraction** | `converter.extract_images_from_pdf` | PDF with internal image filenames containing `../../evil.png` | Reject traversal or clamp to `abs_output_dir` | Strict boundary check: `os.path.abspath(out_name).startswith(abs_output_dir)` enforces confinement. | **PASS** |
| **Executable Launch via Desktop Services** | `base_tool._open_file` | Output file path pointing to `malware.exe`, `script.bat`, or `payload.vbs` | Block execution; reject non-whitelisted extensions | Blocked: `ext not in self.SAFE_EXTENSIONS` triggers `QMessageBox.warning("Security Restriction")`. | **PASS** |
| **Arbitrary Directory Launch** | `base_tool._open_folder` | Non-existent directory or malformed string | Gracefully handle without crashing | Checks `os.path.isdir(folder)`, displays clean warning if invalid. | **PASS** |
| **Decompression Bomb Attack** | `converter.images_to_pdf` | Massive pixel dimensions (e.g. 50,000 x 50,000 px image) | Refuse decompression or enforce memory limits | `Image.MAX_IMAGE_PIXELS = 100_000_000` set; raises `DecompressionBombError` before buffer allocation. | **PASS** |
| **Extreme Resolution DoS (PDF to Images)** | `converter.pdf_to_images` | User requests `dpi=2400` or `dpi=10000` | Clamp to safe resolution bounds | `safe_dpi = max(36, min(int(dpi), 600))` strictly enforces bounds. | **PASS** |
| **Extreme Resolution DoS (Grayscale/Invert)** | `optimizer.pdf_to_grayscale`, `optimizer.invert_pdf_colors` | User or script requests `dpi=2400` | Clamp to safe bounds | **FAIL**: No clamping present; allocates up to 1.6 GB RAM per page, causing MemoryError. (Finding F-003) | **FAIL** |
| **Zero-Byte File Injection** | `organizer.get_pdf_page_count`, `optimizer.repair_pdf` | 0-byte file (`zero.pdf`) | Handle gracefully with clear user error | PyMuPDF raises `EmptyFileError`; GUI worker catches and displays `QMessageBox.critical`. | **PASS** |
| **Malformed Non-PDF Binary** | `optimizer.repair_pdf`, `converter.pdf_to_docx` | Random ASCII/binary bytes (`garbage.pdf`) | Catch parser exception without crash | PyMuPDF raises `FileDataError`; worker thread reports failure to UI without process death. | **PASS** |
| **Unbounded / Malformed Range Injection** | `organizer.parse_page_ranges` | Strings like `"-5--1"`, `"1-9999999999"`, `"abc, %$#*"` | Ignore invalid tokens; clamp ranges to `[1, max_pages]` | Robust parsing: negative ignored, huge clamped to `max_p`, malformed tokens discarded. | **PASS** |
| **Empty File Password Authentication** | `security.unlock_pdf` | Encrypted PDF with wrong password or empty string | Reject decryption; do not produce unencrypted output | `doc.authenticate(password)` returns 0; raises `ValueError("Incorrect password")`. | **PASS** |
| **Multi-File Output Success Actions** | `base_tool._on_task_finished` | Tool returning `List[str]` (`split_pdf`, `pdf_to_images`) | Open first output file or enclosing folder | **FAIL**: Passes `str(list)` string repr; "Open File" and "Open Folder" both fail with "Not Found". (Finding F-001) | **FAIL** |
| **XML Metacharacters in Office Text** | `converter.docx_to_pdf`, `pptx_to_pdf` | Word/PPTX containing `<tag>` or unclosed `<` | Escape XML for ReportLab fallback | **FAIL**: ReportLab throws `ValueError: paraparser: syntax error` on unescaped `<` characters. (Finding F-005) | **FAIL** |
| **Web Demo Image Parsing (WebP/BMP)** | `index.html` `runImagesToPdf` | User selects `.webp` or `.bmp` image | Convert or provide clear validation | **FAIL**: Calls `doc.embedJpg` unconditionally on non-PNG; crashes in browser console. (Finding F-006) | **FAIL** |

---

## 2. Verdict on Execution Boundaries

The core sandbox and file system boundary controls are robustly implemented: arbitrary process execution and path traversal are prevented. However, three logic and resource boundary defects (**F-001**, **F-003**, and **F-005**) must be addressed to ensure complete fault tolerance against hostile or extreme inputs.
