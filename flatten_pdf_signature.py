#!/usr/bin/env python3
"""
flatten_pdf_signature.py — strip leftover signature/form-field widgets from a PDF.

Why this exists
---------------
When you sign a PDF in macOS Preview (Markup > Sign), the visible ink is written
as ordinary vector page content, but Preview ALSO leaves behind an empty
signature *form-field widget* (the orange "SIGN" placeholder) and an AcroForm.
Preview hides that placeholder; Adobe Acrobat renders it as "weird shit" — an
orange SIGN tab / sign-here flag floating over your signature.

This script removes those widgets and nulls the AcroForm, leaving the real ink
(page content) untouched. Nothing is rasterized — all pages stay vector and
text-searchable.

Caveat: on any page that contains a widget, this clears that page's annotation
list. For a Preview-signed doc the only annotation is the stray widget (the ink
is page content, not an annotation), so this is exactly right. If your PDF has
other annotations you care about (links, comments) on the SAME page as a widget,
they'd be removed too — rare for a signature cover page, but worth knowing.

Usage
-----
    flatten_pdf_signature.py INPUT.pdf [OUTPUT.pdf]

If OUTPUT is omitted, writes "INPUT - FLAT.pdf" next to the input.

Requires: PyMuPDF  (pip install pymupdf)
"""
import sys
import os

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("PyMuPDF not installed.  Run:  pip install pymupdf")


def flatten(src_path, out_path):
    doc = fitz.open(src_path)
    cleared_pages = 0

    for page in doc:
        widgets = list(page.widgets()) if page.widgets() else []
        if not widgets:
            continue
        # The ink signature is page content and survives; only the widget(s)
        # live in /Annots. Clear this page's annotation list.
        doc.xref_set_key(page.xref, "Annots", "[]")
        cleared_pages += 1

    # Remove the document-level AcroForm so Adobe sees no dangling signature field.
    doc.xref_set_key(doc.pdf_catalog(), "AcroForm", "null")

    doc.save(out_path, garbage=4, deflate=True, clean=True)
    doc.close()
    return cleared_pages


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__.strip())

    src = argv[1]
    if not os.path.isfile(src):
        sys.exit(f"No such file: {src}")

    if len(argv) >= 3:
        out = argv[2]
    else:
        base, ext = os.path.splitext(src)
        out = f"{base} - FLAT{ext}"

    n = flatten(src, out)
    print(f"Cleared widgets on {n} page(s).")
    print(f"Wrote: {out}")


if __name__ == "__main__":
    main(sys.argv)
