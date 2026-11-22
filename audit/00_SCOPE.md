# Audit Scope: FileHub PDF Studio (kconverts)

**Audit Version:** 1.0  
**Date:** 2026-11-22  
**Target Repository:** `https://github.com/suhas-hoskere/kconverts.git`  
**Branch:** `main` (Commit `2e005ea`)  
**Lead Auditor:** Independent Security & Quality Auditor  

---

## 1. System Overview & Architecture
FileHub PDF Studio is a 100% offline, privacy-first desktop PDF utility suite built with **PyQt6** and **Python 3.14**, utilizing specialized local processing engines (**PyMuPDF/fitz, pdf2docx, pdfplumber, python-pptx, reportlab, Pillow, pypdf**). It includes a companion static web landing page (`index.html` / `web/index.html`) featuring a client-side WebAssembly/JavaScript (`pdf-lib`) in-browser demo.

**Architecture Profile:**
- **Zero Cloud / Zero Network:** No cloud server, backend API, remote database, user authentication system, or external telemetry/tracking.
- **Local Sandbox / Memory Boundaries:** All operations occur within local memory and the executing user's file system permissions.
- **Web Component:** Completely static, client-side only; zero server-side file transmission.

---

## 2. In-Scope Targets

### A. Desktop Application Source Code
- **Entry & Architecture:** `run.py`, `start.bat`
- **Engine Processing Core (`src/engine/`):**
  - All 32 PDF/Office/Image manipulation tools (`merge_split.py`, `organize_engine.py`, `edit_pdf.py`, `sign_pdf.py`, `watermark_engine.py`, `page_numbers.py`, `metadata_engine.py`, `compare_engine.py`, `compress_engine.py`, `repair_engine.py`, `flatten_engine.py`, `grayscale_engine.py`, `invert_engine.py`, `pdf_to_pdfa.py`, `converters_from_pdf.py`, `converters_to_pdf.py`, `security_engine.py`, `nup_engine.py`).
- **User Interface (`src/ui/`):**
  - Desktop UI views, drag-and-drop file inputs, workers/threads, theme styling (`src/ui/theme.py`), and error/dialog handling.

### B. Companion Web Platform
- `index.html` (root) and `web/index.html` (companion portal).
- Client-side scripts (`pdf-lib.min.js`, Lucide icons).
- Assets and responsive design stylesheets.

### C. Repository Hygiene & Supply Chain
- Full Git history search for credentials, personal data, or private keys.
- Dependency supply chain analysis (`requirements.txt`, installed packages).
- License compliance (GPL/AGPL vs Apache/MIT compatibility, specifically PyMuPDF licensing).

### D. Quality, Reliability & Safety
- Engine fuzzing and input validation against malformed or hostile PDFs.
- Resource bounds: memory exhaustion (zip/decompression bombs, high DPI allocation), endless loops.
- File path handling: path traversal, command injection, shell execution via desktop services.

---

## 3. Out of Scope / Dormant Modules

In accordance with `MASTER_PROJECT_PROMPT.md` module matrix (§1.3):
- **M1 (Auth & Access):** N/A (local desktop utility; no login, passwords, sessions, or roles).
- **M2 (Payments & Billing):** N/A (100% free; zero payment gateways or transaction processing).
- **M4 (AI Features / LLMs):** N/A (pure algorithmic and deterministic local processing; no LLM APIs or prompt injection vectors).
- **M5 (Mobile):** N/A (Windows desktop target).
- **M6 (Multi-tenancy):** N/A (single-user local execution).
- **M7 (Public API & Webhooks):** N/A (no network listeners or webhooks).
- **M8 (Messaging / Notifications):** N/A (no SMS, email, or push notifications).
- **M9 / M10 (Children / Regulated Financial/Health Data):** N/A (no telemetry, no collection).
- **M11 (E-commerce):** N/A (no store, checkout, or cart).
- **M12 (UGC / Moderation):** N/A (no public user content sharing).
- **M13 (Tracking & Cookies):** N/A (zero cookies, zero analytics scripts, zero tracking).

---

## 4. Audit Tools & Environments

- **Environment:** Local Windows workstation (`d:\projects\filehub`), Python 3.14.7.
- **Static Analysis Tools:** Custom AST vulnerability analyzer, Bandit / Pip-audit, Git history inspection (`git log -S`, `git grep`).
- **Dynamic Testing:** Python `unittest` / `pytest`, PyQt6 headless offscreen test harness (`tests/test_engines.py`, `tests/test_gui.py`), memory bounds testing with Pillow/PyMuPDF malformed files.
- **Web Testing:** Static HTML analysis, SRI checks, DOM injection / XSS analysis in client-side reader.

---

## 5. Limitations & Caveats

1. **No Production / Staging Server:** Because the architecture is serverless and offline, traditional network penetration testing (e.g., OWASP ZAP on live cloud APIs, server header inspection, TLS ciphers) does not apply to the desktop utility.
2. **User Privileges:** The application runs with the privileges of the executing user. Windows OS sandbox escaping is out of scope.
