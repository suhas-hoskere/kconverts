# Retest Checklist for Pass 2 Remediation: FileHub PDF Studio

**Audit Version:** 1.0  
**Date:** 2026-11-22  
**Target:** Pass 2 Verification Suite

---

Every finding identified in Pass 1 must be retested in Pass 2 using the specific test procedure defined below. No finding may be marked `FIXED (verified)` until its corresponding test passes with captured evidence.

| Finding ID | Title | Severity | Reproduction & Retest Procedure | Expected Result After Fix |
| :--- | :--- | :--- | :--- | :--- |
| **F-001** | Broken Success Dialog Actions for Multi-File Tools | High | 1. In GUI, open `Split PDF`, split a multi-page PDF into a chosen folder.<br>2. On success popup, click "Open File" and "Open Folder".<br>3. Repeat with `PDF to Images`. | Dialog shows clean file count/directory path. "Open File" opens the first generated file or primary output. "Open Folder" opens the enclosing output directory in Windows Explorer without errors. |
| **F-002** | Missing Repository License & AGPL-3.0 Disclosure | High | 1. Check for `LICENSE` in repository root.<br>2. Verify text corresponds to GNU Affero General Public License v3.0.<br>3. Verify `README.md` documents AGPL-3.0 and Artifex attribution. | `LICENSE` file exists and is recognized as AGPL-3.0; README accurately states licensing terms. |
| **F-003** | Unclamped DPI in Grayscale, Invert Colors, and PPTX | Medium | 1. Call `pdf_to_grayscale(sample, out, dpi=2400)`.<br>2. Call `invert_pdf_colors(sample, out, dpi=2400)`.<br>3. Call `pdf_to_pptx(sample, out, dpi=2400)`. | All three functions clamp DPI to safe maximum (e.g. 600 DPI) before invoking `get_pixmap()`. Execution completes within safe RAM footprint (<100MB) without memory spikes. |
| **F-004** | Document Handle Leaks in Engine Functions on Save Failure | Medium | 1. Invoke `protect_pdf`, `compress_pdf`, and `repair_pdf` pointing to an invalid/read-only output destination (e.g. `Z:\invalid\out.pdf`).<br>2. Catch expected exception.<br>3. Immediately verify source file can be deleted or renamed without OS file lock errors (`PermissionError: [WinError 32]`). | `try ... finally: doc.close()` ensures file handle is released even when `doc.save()` fails. File can be manipulated immediately. |
| **F-005** | ReportLab Fallbacks Crash on `<` and `&` Characters | Medium | 1. Create a DOCX, PPTX, or XLSX containing text `if x < 10 and y > 5 & z == 0` and unclosed `<tag`.<br>2. Run conversion using ReportLab fallback. | `html.escape()` or `xml.sax.saxutils.escape()` escapes special characters; PDF is generated cleanly without `paraparser: syntax error`. |
| **F-006** | Web Demo Images-to-PDF Fails on WebP and BMP Files | Medium | 1. In `index.html` web demo, upload a `.webp` and `.bmp` image.<br>2. Click "Create PDF". | App either converts via HTML5 Canvas rasterization fallback to PNG/JPEG prior to `pdf-lib` embedding, or UI gracefully limits accepted types to JPG/PNG. |
| **F-007** | Missing Subresource Integrity (SRI) on Web Portal | Low | 1. Inspect `<script>` tag in `index.html` and `web/index.html`.<br>2. Verify `integrity="sha384-..."` and `crossorigin="anonymous"` are present. | Browser validates script integrity against cryptographically pinned SHA-384 hash. |
| **F-008** | Missing `.env` and Key Patterns in `.gitignore` | Low | 1. Inspect `.gitignore`.<br>2. Create a dummy `.env` and `.env.local` file.<br>3. Run `git status`. | `.gitignore` ignores `.env*`, `*.pem`, `*.key`; `git status` shows untracked working tree clean. |
