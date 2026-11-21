# FileHub PDF Studio 📑

> **100% Offline, Free, and Privacy-First Desktop Clone of iLovePDF.**  
> Process, convert, compress, sign, and edit PDFs locally on your PC. No file size limits, no server uploads, and no subscriptions.

---

## 🚀 Quick Start

You can launch the app immediately using either method:

### Method 1: Double-Click Launcher
Double-click [`start.bat`](file:///d:/projects/filehub/start.bat) in the project folder.

### Method 2: Terminal / PowerShell
```powershell
cd d:\projects\filehub
python run.py
```

---

## 🛠️ Complete Feature Comparison (iLovePDF vs. FileHub)

FileHub provides **22 offline desktop tools** matching and exceeding iLovePDF capabilities:

| Category | Feature / Tool | FileHub Offline Capability | Engine |
| :--- | :--- | :--- | :--- |
| **Organize** | **Merge PDF** | Combine multiple PDFs in custom order with Move Up/Down controls | PyMuPDF |
| | **Split PDF** | Extract single pages, custom ranges (`1-3, 5, 8-10`), or fixed chunks | PyMuPDF |
| | **Organize Pages** | Visual thumbnail grid: reorder, delete, and rotate individual pages | PyMuPDF / Qt |
| | **Rotate PDF** | Batch rotate all, odd/even, or custom page ranges (90°, 180°, 270°) | PyMuPDF |
| | **Crop PDF** | Trim page margins, white borders, and custom view boundaries | PyMuPDF |
| **Edit** | **Edit PDF** | Interactive canvas: add text boxes, blackout redaction, whiteout & stamps | PyMuPDF / Qt |
| | **Sign PDF** | Smooth handwritten signature drawing pad, image stamps & date stamps | PyMuPDF / Qt |
| | **Watermark** | Diagonal/horizontal text stamp with opacity, angle, and font controls | PyMuPDF |
| | **Page Numbers** | Custom formats (`Page X of Y`), selectable positions (top/bottom, left/center/right) | PyMuPDF |
| | **Edit Metadata** | Inspect, update, or strip document title, author, subject, and keywords | PyMuPDF |
| **Optimize** | **Compress PDF** | Recommended, Extreme, or Low compression levels with stream optimization | PyMuPDF + Pillow |
| | **Repair PDF** | Re-index corrupt xref tables and reconstruct broken PDF streams | PyMuPDF |
| | **Flatten PDF** | Bake interactive form fields, annotations, and widgets into permanent graphics | PyMuPDF |
| | **Grayscale PDF** | Convert colored PDFs to crisp monochrome / grayscale to save ink and size | PyMuPDF |
| **Convert from PDF** | **PDF to Word (.docx)** | High-fidelity layout, formatting, tables, and image reconstruction | pdf2docx |
| | **PDF to Excel (.xlsx)** | Automatic table detection into formatted Excel worksheets | pdfplumber + openpyxl |
| | **PDF to Images** | High-DPI page rendering (PNG/JPEG) **and** raw embedded image extraction | PyMuPDF + Pillow |
| | **OCR & Text** | Fast digital text extraction & offline neural OCR for scanned pages | PyMuPDF / RapidOCR |
| **Convert to PDF** | **Word to PDF** | Direct offline conversion from `.docx` to standard PDF | Word COM / ReportLab |
| | **Images to PDF** | Convert JPG, PNG, WebP, BMP with custom page size and orientation | PyMuPDF + Pillow |
| **Security** | **Protect PDF** | Military-grade AES-256 encryption with password and permission flags | PyMuPDF Crypto |
| | **Unlock PDF** | Strip passwords and document restrictions completely | PyMuPDF |

---

## 🔒 100% Offline & Private

* **Zero Cloud Uploads:** All PDF parsing, converting, and rendering happens entirely in your local RAM and disk.
* **No File Size Restrictions:** Process 5 MB or 5 GB documents without hitting artificial tier limits.
* **Async Processing:** Worker threads guarantee the interface never freezes during intensive operations.
* **Interactive Canvas:** Visual page editor and signature drawing pad with live preview.
* **Real-time Search & Filter:** Filter by Organize, Convert, Optimize, Security, or Edit categories, or search across tools instantly.

---

## 🧪 Automated Test Suite

To verify all engines and GUI integration:
```powershell
python tests/test_engines.py
python tests/test_gui.py
```
