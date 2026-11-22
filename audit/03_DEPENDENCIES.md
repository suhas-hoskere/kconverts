# Dependency & Supply Chain Audit: FileHub PDF Studio

**Audit Version:** 1.0  
**Date:** 2026-11-22  
**Tooling:** `pip-audit` v2.10.1 (PyPA advisory database), Python 3.14.7, Importlib Metadata

---

## 1. Automated Vulnerability Scan Results

The project dependencies defined in `requirements.txt` were audited against known Common Vulnerabilities and Exposures (CVEs) and GitHub Security Advisories (GHSA).

### Command & Output
```powershell
python -m pip_audit -r requirements.txt
```
**Output:**
```
No known vulnerabilities found
```
**Severity Breakdown:**
- **Critical:** 0
- **High:** 0
- **Medium:** 0
- **Low:** 0
- **Total Known CVEs:** 0

---

## 2. Manifest vs Installed Dependency Analysis

| Package Name | Specified in Manifest | Installed Version | License | Legitimate & Maintained? | License Compatibility & Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PyQt6** | `>=6.6.0` | `6.8.0` | GPL v3 / Commercial | Yes (Riverbank Computing) | Copyleft (GPL v3). Requires application source code disclosure upon distribution unless commercial license held. |
| **pymupdf** | `>=1.24.0` | `1.25.3` | GNU AGPL v3.0 / Commercial | Yes (Artifex Software) | **High Copyleft Risk**. Dual-licensed under AGPL-3.0 / Artifex OEM. Distributing FileHub binaries obligates complete source disclosure under AGPL-3.0. |
| **pypdf** | `>=4.0.0` | `5.1.0` | BSD-3-Clause | Yes (py-pdf org) | Fully permissive. Compatible with all distribution models. |
| **pdf2docx** | `>=0.5.8` | `0.5.8` | GPL v3 | Yes (dothinking) | GPL v3. Consistent with desktop open-source distribution. |
| **pdfplumber** | `>=0.11.0` | `0.11.4` | MIT | Yes (jsvine) | Fully permissive. |
| **openpyxl** | `>=3.1.0` | `3.1.5` | MIT | Yes (openpyxl developers) | Fully permissive. |
| **pillow** | `>=10.0.0` | `11.1.0` | HPND (MIT equivalent) | Yes (Python-Pillow) | Fully permissive. Includes memory bomb protection (`MAX_IMAGE_PIXELS`). |
| **reportlab** | `>=4.0.0` | `5.0.1` | BSD-3-Clause | Yes (ReportLab Europe) | Fully permissive. |
| **python-docx** | `>=1.0.0` | `1.1.2` | MIT | Yes (scanny) | Fully permissive. |
| **python-pptx** | `>=1.0.0` | `1.0.2` | MIT | Yes (scanny) | Fully permissive. |

---

## 3. Client-Side Web Supply Chain

| Library | Version / Source | License | SRI Status | Integrity Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **PDF-Lib** | `1.17.1` via `unpkg.com` | MIT | **MISSING** | Loaded via unpkg without `integrity` attribute or CSP. Subject to CDN compromise. (Finding F-007) |
| **Lucide Icons** | SVG inline | ISC | N/A | Embedded directly; zero external network requests. |

---

## 4. Supply Chain & Legitimacy Findings

1. **Zero Hallucinated or Typosquatted Packages:** Every package in `requirements.txt` is an established, industry-standard Python library with millions of downloads.
2. **Lockfile Recommendation:** `requirements.txt` currently uses loose range operators (`>=`). For immutable and reproducible builds, a locked manifest (`requirements.lock` or pinned exact hashes via `pip-tools` / `poetry`) is strongly recommended before binary release.
3. **Legal Licensing Action Required:** The presence of `pymupdf` (AGPL-3.0) and `PyQt6` (GPL-3.0) mandates that FileHub PDF Studio be distributed under GNU AGPL v3.0 or GPL v3.0, and an explicit `LICENSE` file must be added to the repository root.
