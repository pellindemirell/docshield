It's easy to miss an IBAN or phone number when you're about to share a screenshot. That's why I built Veilnexa.

Veilnexa highlights possible Turkish national ID numbers, TR IBANs, phone numbers, and email addresses in PNG and JPEG images. You can review, move, remove, or add boxes. Once you approve them, you can download a new PNG with the selected pixels permanently blacked out.

I used Tesseract to read Turkish and English text. I built the rules that match the text to its location, the review editor, and the PNG export. On the same 108 independent synthetic documents, the previous version found 302 of 384 labeled fields; the updated version found all 384. That result doesn't establish accuracy on real documents. Always review the whole image before sharing it.

To try it:
1. Visit https://veilnexa.streamlit.app/ and pick a fictional sample.
2. Run the analysis, then review and adjust the boxes.
3. Approve the result and download the new PNG.

For personal documents, use the local mode on your own computer. Windows setup and usage: https://github.com/pellindemirell/veilnexa/blob/main/docs/marketing/WINDOWS-KULLANIM.md (Turkish instructions with PowerShell commands).

Source code and benchmark: https://github.com/pellindemirell/veilnexa

The Windows candidate uses a different native OCR build. A separate observation on the original 20 known synthetic documents found 70 true positives, no false positives and 2 missed fields, with P95 3.252 s. The historical 108-document result is not a performance guarantee for this package.

Editorial note — do not publish yet: Clean Windows acceptance and the packaged release are pending. There is no verified direct download URL to add to this draft. Current status: https://github.com/pellindemirell/veilnexa/blob/main/docs/FINAL-DELIVERY-REPORT.md

#Python #OpenSource #DataPrivacy
