# FileHub PDF Studio 📑

> **100% Offline, Free, and Privacy-First Desktop PDF Suite.**  
> Complete local clone and expansion of iLovePDF, Smallpdf, and Acrobat Pro with **32 offline tools**.  
> Zero cloud uploads, no file size limits, and no subscriptions.

---

## 🚀 Quick Start

Launch the application immediately using either method:

### Method 1: Double-Click Launcher
Double-click [`start.bat`](file:///d:/projects/filehub/start.bat) in the project folder.

### Method 2: Terminal / PowerShell
```powershell
cd d:\projects\filehub
python run.py
```

---

## 🛠️ Complete 32-Tool Suite Matrix

| Category | Tool | Description & Engine |
| :--- | :--- | :--- |
| **Organize** | **Merge PDF** | Combine multiple PDFs in custom order with Move Up/Down controls |
| | **Split PDF** | Extract single pages, custom ranges (`1-3, 5, 8-10`), or fixed chunks |
| | **Organize Pages** | Visual drag-and-drop page sorter, delete and rotate individual pages |
| | **Rotate PDF** | Batch rotate all, odd/even, or custom page ranges (90°, 180°, 270°) |
| | **Crop PDF** | Trim document margins, white borders, and custom view boundaries |
| | **Remove Pages** | Fast numeric page deletion: enter `2, 4, 7-10` to instantly purge pages |
| | **Extract Pages** | Fast numeric page extraction: pull selected pages into a new file |
| | **N-Up & Booklet** | Tile 2-Up (side-by-side) or 4-Up (grid) pages per sheet for study handouts |
| **Edit** | **Edit PDF** | Interactive canvas: add text boxes, blackout redaction, whiteout & stamps |
| | **Sign PDF** | Smooth handwritten signature drawing pad, image stamps & date stamps |
| | **Watermark** | Diagonal/horizontal text stamp with opacity, angle, and font controls |
| | **Page Numbers** | Custom formats (`Page X of Y`), selectable positions (top/bottom, left/center/right) |
| | **Edit Metadata** | Inspect, update, or strip document title, author, subject, and keywords |
| | **Compare PDFs** | Compare two PDF versions and generate a side-by-side textual diff report |
| **Optimize** | **Compress PDF** | Recommended, Extreme, or Low compression levels with stream optimization |
| | **Repair PDF** | Re-index corrupt xref tables and reconstruct broken PDF streams |
| | **Flatten PDF** | Bake interactive form fields, annotations, and widgets into permanent graphics |
| | **Grayscale PDF** | Convert colored PDFs to crisp monochrome / grayscale to save ink and size |
| | **Invert Colors** | Invert RGB spectrum for dark mode night reading or contrast printing |
| | **PDF to PDF/A** | Standardize documents for ISO-compliant long-term archiving |
| **Convert from PDF** | **PDF to Word (.docx)** | High-fidelity layout, formatting, tables, and image reconstruction via pdf2docx |
| | **PDF to Excel (.xlsx)** | Automatic table detection into formatted Excel worksheets via pdfplumber |
| | **PDF to PowerPoint (.pptx)** | Reconstruct PDF pages into Microsoft PowerPoint slides via python-pptx |
| | **PDF to Images** | High-DPI page rendering (PNG/JPEG) **and** raw embedded image extraction |
| | **OCR & Text** | Fast digital text extraction & offline neural OCR for scanned pages |
| | **Searchable PDF** | Embed an invisible OCR text layer (render_mode=3) for Ctrl+F search & copy |
| **Convert to PDF** | **Word to PDF** | Direct offline conversion from `.docx` to standard PDF |
| | **Excel to PDF** | Convert `.xlsx` workbooks into formatted PDF documents |
| | **PowerPoint to PDF** | Convert `.pptx` decks into standard PDF presentations |
| | **Images to PDF** | Convert JPG, PNG, WebP, BMP with custom page size and orientation |
| **Security** | **Protect PDF** | Military-grade AES-256 encryption with password and permission flags |
| | **Unlock PDF** | Strip passwords and document restrictions completely |

---

## 🌐 Web Portal & In-Browser Demo

A lightweight companion web app and landing page is included in [`web/index.html`](file:///d:/projects/filehub/web/index.html) (and root [`index.html`](file:///d:/projects/filehub/index.html) for instant GitHub Pages deployment):
* **Live In-Browser Demo:** Merge, rotate, split, and convert images to PDF directly inside the browser using client-side `pdf-lib` (zero server uploads).
* **Desktop Showcase:** Interactive 32-tool feature browser with live filtering and search.
* **Architecture Comparison:** Highlights why the desktop app is unlimited, 100% offline, and vastly superior to cloud alternatives.

---

## 🔒 100% Offline & Private

* **Zero Cloud Uploads:** All PDF parsing, converting, and rendering happens entirely in your local RAM and disk.
* **No File Size Restrictions:** Process 5 MB or 5 GB documents without hitting artificial tier limits.
* **Async Processing:** Worker threads guarantee the interface never freezes during intensive operations.
* **Liquid Glass & Pure Pitch Black UI:** Engineered with Apple visionOS/Linear inspired authentic liquid glass translucency, specular meniscus rim highlights, volumetric ambient shadows, and 100% pure pitch black (`#000000`) canvas (zero purple/navy tinting) with a one-click Light/Dark toggle.
* **Real-time Search & Filter:** Filter by Organize, Convert, Optimize, Security, or Edit categories, or search across all 32 tools instantly.

---

## 🧪 Automated Test Suite

To verify all engines and GUI integration:
```powershell
python tests/test_engines.py
python tests/test_gui.py
```

---

## 📄 License & Attribution

FileHub PDF Studio is free software licensed under the **GNU Affero General Public License v3.0 (GNU AGPL v3.0)**. See [`LICENSE`](file:///d:/projects/filehub/LICENSE) for complete terms.

* **Core Engine:** Powered by [PyMuPDF](https://github.com/pymupdf/PyMuPDF) (Copyright © Artifex Software, Inc., licensed under GNU AGPL v3.0).
* **Interface:** Powered by [PyQt6](https://riverbankcomputing.com/software/pyqt/) (Copyright © Riverbank Computing Limited, licensed under GNU GPL v3.0).
* **Web Demo:** Powered by [PDF-Lib](https://pdf-lib.js.org/) (MIT License).
