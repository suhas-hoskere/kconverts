# Compliance & Regulatory Status: FileHub PDF Studio

**Audit Version:** 1.0  
**Audit Date:** 2026-11-22  
**Target Architecture:** 100% Offline Desktop Application + Static Client-Side Web Portal  
**Primary Jurisdictions:** India (DPDP Act 2023 / CERT-In Directions 2022) & International (GDPR / CCPA)

---

## 1. Regulatory Assessment Summary

| Regulation / Framework | Applicability | Compliance Status | Key Evidence / Basis |
| :--- | :--- | :--- | :--- |
| **India DPDP Act (2023)** | Applicable (Personal data processed locally) | **COMPLIANT BY ARCHITECTURE** (Partial docs) | 100% local processing; zero data transmission to cloud/servers; zero data retained on exit. Requires explicit local privacy disclosure document. |
| **CERT-In Directions (2022)** | N/A (Zero network server infrastructure) | **EXEMPT / NOT APPLICABLE** | No server logs, system logs, or network traffic to retain; standalone local client only. |
| **GDPR (Regulation EU 2016/679)** | Applicable to EU users | **COMPLIANT BY ARCHITECTURE** | Zero trackers, zero cookies, zero third-party data sharing. Document data never leaves the user's personal device. |
| **CCPA / CPRA (California)** | Applicable | **EXEMPT / COMPLIANT** | No sale or sharing of personal data; no remote collection. |
| **Open Source Licensing (AGPL-3.0 / GPL-3.0)** | Direct Application | **NEEDS LEGAL / REMEDIATION** | PyMuPDF uses AGPL-3.0; PyQt6 uses GPL-3.0. Repository currently lacks a `LICENSE` file. Release requires explicit GNU AGPL-3.0 licensing or Artifex commercial license. (Finding F-002) |

---

## 2. DPDP Act (India, 2023) Itemized Checklist

- **IN-01 Notice & Purpose:**  
  *Status:* **PARTIAL**  
  *Evidence:* The desktop app and web portal clearly display "100% Offline & Private: Zero Cloud Uploads". However, a formal `PRIVACY.md` detailing technical guarantees (zero socket connections, zero analytics, zero crash reporting) is absent from the repository.
- **IN-02 Consent & Minimization:**  
  *Status:* **DONE**  
  *Evidence:* File selection is initiated exclusively by explicit user drag-and-drop or file picker dialogs. No background disk scanning or automated file access occurs.
- **IN-03 Withdrawal & Data Rights:**  
  *Status:* **DONE**  
  *Evidence:* All intermediate data resides in transient Python objects and temporary OS scratch buffers. Closing the application or deleting the output file immediately erases all processed data from RAM.
- **IN-04 Data Security Safeguards (SEC-16):**  
  *Status:* **DONE**  
  *Evidence:* AES-256 document encryption (`PDF_ENCRYPT_AES_256`) supported; forensic redaction completely purges underlying vector text and image pixels from PDF streams.
- **IN-10 Data Residency:**  
  *Status:* **DONE**  
  *Evidence:* All bytes remain strictly on the host operating system of the executing user in India (or country of use). No cross-border data transfer occurs.
- **IN-17/18 Payments & Sensitive ID Data:**  
  *Status:* **NOT APPLICABLE**  
  *Evidence:* Zero payment processing, zero Aadhaar/PAN collection or storage.

---

## 3. Intellectual Property & Licensing Checklist (IN-23 / INT-23)

- **Artifex PyMuPDF (AGPL-3.0):**  
  *Status:* **NEEDS REMEDIATION (Finding F-002)**  
  *Analysis:* `pymupdf` is licensed under GNU AGPL v3.0 (with an Artifex commercial option). If the project distributes binaries (e.g. PyInstaller `.exe`), the distributor must make the complete source code available under GNU AGPL v3.0.  
  *Remediation:* Add a standard `LICENSE` file containing the GNU Affero General Public License v3.0 to the project root, and include the Artifex copyright notice in `README.md`.
- **Riverbank PyQt6 (GPL-3.0 / Commercial):**  
  *Status:* **COMPATIBLE UNDER AGPL/GPL**  
  *Analysis:* PyQt6 is licensed under GPL v3.0. AGPL v3.0 and GPL v3.0 are fully compatible for desktop open-source distribution.

---

## 4. Verification Sources & Timestamps
- Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023, Ministry of Law and Justice, Govt of India).
- Artifex Software Licensing Terms (Artifex Commercial vs GNU AGPL v3.0).
- Python Package Index & SPDX License Expressions (Verified 2026-11-22).
