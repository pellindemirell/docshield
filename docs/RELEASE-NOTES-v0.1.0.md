# Veilnexa v0.1.0 — prepared release notes

**READY as a review draft; NOT PUBLISHED.** No tag or GitHub Release was created. PR #14 was merged with explicit approval as d82d652, preserving all13 phase commits. The same live app now runs the frozen pipeline and passed renewed anonymous checks. The user authorizes publication after all mandatory gates pass; no new release approval is pending. Clean Windows x64 acceptance and the open Cloud equality condition remain unresolved.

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

## Windows distribution candidate (not published)

A local 113,800,751-byte `Veilnexa-Windows-x64.zip` was built from `3e446a46c32d7c3c2e4a4740ee29fda5ecf0fe92`. SHA-256: `79736f209bbb7dafd32adab4953d492d980d34fb5ff88e25fc55ec2aeaf77644`. It bundles CPython 3.13.14, static Tesseract 5.5.5, tur/eng models and the preserved runtime/native/frontend notices. [Redistribution review](WINDOWS-LICENSE-AUDIT.md) and [delivery evidence](FINAL-DELIVERY-REPORT.md).

The actual extracted EXE passed synthetic PNG/JPEG OCR, box editing, review, complete PNG pixels/metadata/download and shutdown on the developer Windows host using Edge. It is unsigned. Clean Windows without installed Python/Git/Tesseract and default-browser handoff are NOT RUN; the helper's `--no-browser` acceptance is not substituted for those checks. No security protection was disabled. No verified public download URL exists yet.

A separate single observation using the bundled runtime on the original 20 known synthetic holdout documents produced **70 TP / 0 FP / 2 FN**, P50 **1.482 s**, P95 **3.252 s**, zero OCR errors. This is not a new blind evaluation, does not replace the historical 108-document results above, and was not followed by tuning. Two missed fields and the over-3-second P95 remain disclosed risks. [Raw native record](benchmarks/windows-native-regression.json).

The observed Cloud Python3.14.10/PyArrow24 profile and Python3.13/PyArrow26 profile each passed all 126 tests in CI. Compatibility is verified; full environment equality remains unresolved without deleting the existing app, which is prohibited.

## Publication gates

- Main merge and existing-app update were approved and completed; renewed live acceptance passed.
- Recheck live acceptance after any candidate deployment.
- Resolve or explicitly decide the Cloud runtime/dependency discrepancy.
- Build and accept the Windows x64 ZIP on a clean test host, then publish v0.1.0 with the verified ZIP and SHA-256. There is no portable download link yet. Do not publish the LinkedIn drafts on the account owner's behalf.

License: [MIT](../LICENSE). [Turkish/English launch drafts](marketing/README.md), actual screenshots/social preview and the local candidate video accompany this draft.
