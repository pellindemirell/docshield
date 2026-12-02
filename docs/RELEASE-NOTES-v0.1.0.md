# Veilnexa v0.1.0 — prepared release notes

**READY as a review draft; NOT PUBLISHED.** No tag or GitHub Release was created. PR #14 was merged with explicit approval as d82d652, preserving all13 phase commits. The same live app now runs the frozen pipeline and passed renewed anonymous checks. Final publication is gated on verified Windows x64 acceptance and release assets.

Privacy Beyond the Surface · Intelligent Sensitive Data Redaction Studio.

## Product

- PNG/JPEG validation and EXIF normalization; Turkish/English Tesseract OCR.
- Candidate Turkish ID, TR IBAN, Turkish phone and ASCII email detection with explicit human review.
- Draw, move, resize and delete boxes; revision-bound approval and output invalidation.
- Permanent black pixel redaction into a new metadata-free RGB PNG; before/after and download.
- Synthetic-only public demo; real documents are restricted to local mode. No external OCR API, user database or global image/text cache.
- Preserved UI design, MIT license, project history and branding updated to Veilnexa.

## Recall candidate

Development data selected orientation control, three complementary OCR passes, conditional deskew/upscaling, geometry-bounded multiline reconstruction and source-coordinate box fusion. CLAHE/broad correction were evaluated and excluded from the mandatory flow. A shared30-second timeout protects the manual fallback path.

Evaluation was locked before tuning:36 development and108 evaluation documents, disjoint template families, nine quality groups including negatives. The108 set was opened once after source freeze; no tuning followed.

| Metric, same108-document set | Previous pipeline | Candidate |
|---|---:|---:|
| TP / FP / FN |302 /4 /82 |384 /0 /0 |
| Precision / Recall / F1 |98.69 /78.65 /87.54% |100 /100 /100% |
| Sensitive pixel coverage |76.08% |99.90% |
| Excess redaction fraction |18.59% |21.04% |
| P50 / P95 analysis |0.387 /0.572s |1.415 /2.920s |
| Sampled process-tree peak RSS |158.4MiB |173.3MiB |

Reference: i7-13700H,31.7GiB RAM, Windows/Python3.13.14, Tesseract5.5.3, OMP_THREAD_LIMIT=1. The original20-document dataset and59TP/2FP/13FN historical report are preserved. Full type/quality breakdown: [independent report](benchmarks/independent-recall-v1.md).

## Validation and limits

125-test full local run passed, plus the new source-freeze integrity gate (126 distinct checks); original93 tests preserved. Real OCR,3 Chromium E2E scenarios, box transforms, PNG pixels, metadata and demo restrictions covered. Linux CI status is recorded separately in LAUNCH-AUDIT.md.

The existing [main demo](https://veilnexa.streamlit.app/) passed two clean anonymous Chromium sessions after the approved reboot. Actual OCR, edit/approval/export/download, all output pixels and metadata were verified; a visitor query could not enable local upload. After the approved merge/update, two new anonymous contexts verified the frozen recall pipeline there; see live-recall-qa.json.

All results are limited synthetic measurements with one font family and a small set of programmatic layouts. They do not guarantee real-document recall, regulatory compliance or complete privacy. Excess redaction and latency increased; P95 is only about80ms below the reference target. Unselected sensitive areas remain visible. Review every output.

Cloud currently uses Python3.14.10 and overrides pinned PyArrow26.0.1 with24.0.0; local/CI use3.13. Full environment synchronization is unresolved. The existing app was preserved; no delete/redeploy was performed.

## Publication gates

- Main merge and existing-app update were approved and completed; renewed live acceptance passed.
- Recheck live acceptance after any candidate deployment.
- Resolve or explicitly decide the Cloud runtime/dependency discrepancy.
- Build and accept the Windows x64 ZIP on a clean test host, then publish v0.1.0 with the verified ZIP and SHA-256. There is no portable download link yet. Do not publish the LinkedIn drafts on the account owner's behalf.

License: [MIT](../LICENSE). [Turkish/English launch drafts](marketing/README.md), actual screenshots/social preview and the local candidate video accompany this draft.
