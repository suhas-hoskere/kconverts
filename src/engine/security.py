import os
from typing import Callable, Optional
import pymupdf


def is_pdf_encrypted(pdf_path: str) -> bool:
    """Check if PDF requires a password to open."""
    if not os.path.exists(pdf_path):
        return False
    doc = pymupdf.open(pdf_path)
    try:
        is_enc = bool(doc.is_encrypted or doc.needs_pass)
    finally:
        doc.close()
    return is_enc


def protect_pdf(
    pdf_path: str,
    output_path: str,
    user_password: str,
    owner_password: Optional[str] = None,
    allow_printing: bool = True,
    allow_copying: bool = True,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Encrypt a PDF file using AES-256 encryption with user and owner passwords.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if not user_password:
        raise ValueError("Password cannot be empty.")

    if not owner_password:
        owner_password = user_password

    if progress_callback:
        progress_callback(2, 5, "Loading document...")

    doc = pymupdf.open(pdf_path)
    try:
        # Calculate permissions
        perm = pymupdf.PDF_PERM_ACCESSIBILITY
        if allow_printing:
            perm |= pymupdf.PDF_PERM_PRINT
        if allow_copying:
            perm |= pymupdf.PDF_PERM_COPY

        if progress_callback:
            progress_callback(4, 5, "Encrypting with AES-256 standard...")

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        doc.save(
            output_path,
            encryption=pymupdf.PDF_ENCRYPT_AES_256,
            user_pw=user_password,
            owner_pw=owner_password,
            permissions=perm,
            deflate=True
        )
    finally:
        doc.close()

    if progress_callback:
        progress_callback(5, 5, "Protected successfully!")

    return output_path


def unlock_pdf(
    pdf_path: str,
    output_path: str,
    password: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> str:
    """
    Remove password protection from an encrypted PDF with leak-proof resource management.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if progress_callback:
        progress_callback(1, 4, "Verifying password...")

    doc = pymupdf.open(pdf_path)
    try:
        if doc.is_encrypted or doc.needs_pass:
            authenticated = doc.authenticate(password or "")
            if not authenticated:
                raise ValueError("Incorrect password. Could not unlock PDF.")

        if progress_callback:
            progress_callback(3, 4, "Decrypting and removing restrictions...")

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        new_doc = pymupdf.open()
        try:
            new_doc.insert_pdf(doc)
            new_doc.save(output_path, deflate=True)
        finally:
            new_doc.close()
    finally:
        doc.close()

    if progress_callback:
        progress_callback(4, 4, "Unlocked successfully!")

    return output_path
