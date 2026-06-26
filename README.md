# flatten-pdf-signature

A tiny utility that strips leftover **signature form-field widgets** from a PDF —
the empty "SIGN here" placeholders macOS **Preview** leaves behind when you sign
a document with *Markup → Sign*.

## The problem

When you sign a PDF in Preview, the visible ink is written as ordinary vector
page content — but Preview **also** leaves behind an empty signature *form-field
widget* (an orange `SIGN` placeholder) plus a document-level AcroForm. Preview
hides that placeholder, so the file looks perfect on your Mac. Open the same
file in **Adobe Acrobat**, though, and Acrobat renders the placeholder — an
orange `SIGN` tab / "sign here" flag floating over your signature.

That's the "looks perfect in Preview, weird in Adobe" bug.

## What this does

- Removes the leftover signature/form-field widget(s).
- Nulls the document AcroForm, so Acrobat sees no dangling signature field.
- **Leaves your real ink signature untouched** (it's page content, not the widget).
- **Nothing is rasterized** — every page stays vector and fully text-searchable.

## Install

```bash
pip install pymupdf
```

(Optionally drop the script on your `PATH`, e.g. `cp flatten_pdf_signature.py ~/bin/`.)

## Usage

```bash
# writes "<input> - FLAT.pdf" next to the input
python3 flatten_pdf_signature.py "Report - SIGNED.pdf"

# or specify an output path
python3 flatten_pdf_signature.py "Report - SIGNED.pdf" "Report - clean.pdf"
```

Example:

```
$ python3 flatten_pdf_signature.py "Report - SIGNED.pdf"
Cleared widgets on 1 page(s).
Wrote: Report - SIGNED - FLAT.pdf
```

## Caveat

On any page that contains a widget, the script clears **that page's** annotation
list. For a Preview-signed document the only annotation is the stray widget (the
ink is page content, not an annotation), so this is exactly right. If a page
happens to carry both a widget **and** other annotations you want to keep
(links, comments), those would be removed too — uncommon on a signature page,
but worth knowing.

## Why not just flatten / rasterize?

Rasterizing the page would bake the orange `SIGN` badge *into* the image, and
would also throw away searchable text. Re-saving through a "flatten transparency"
pass doesn't help either, because the badge isn't a transparency artifact — it's
a form-field widget. Removing the widget is the correct, lossless fix.

## Requirements

- Python 3
- [PyMuPDF](https://pymupdf.readthedocs.io/) (`pip install pymupdf`)

## License

MIT — see [LICENSE](LICENSE).
