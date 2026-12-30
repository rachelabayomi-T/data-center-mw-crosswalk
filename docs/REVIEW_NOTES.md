# Final editorial review — December 30, 2026

## Main revisions
- Rewrote the abstract and tightened the contribution and limitations; retained the 23 measures, original source counts and complete quantitative evidence.
- Separated tracked, approved, contracted, forecast and metered quantities; explicitly avoided interpreting the queue/peak scale comparison as a realization probability.
- Clarified gross facility versus grid-only power; specified the assumptions for on-site contract sizing and energy-based PUE; distinguished forecast factors from meter-based utilization.
- Corrected monthly growth convention to first-to-twelfth peak (11 growth intervals); recalculated the mean/highest ratios and regenerated Figure 9.
- Clarified EIA's proposed reporting threshold, ERCOT RFI scope (25 MW, issued September, responses reported October), PJM category/load-shift scope and the November 9 compliance filing. Threshold translations are now expressly conditional illustrations, not regulatory equivalents.
- Added source pinpoints and a capital planning/unit-economics subsection; strengthened the distinction between metered demand and billing floors.
- Revised figures for classification of the mixed ERCOT queue, April missing data, on-site scenario notation and figure correspondence.

## Verification scope
Arithmetic, scripts, extracted tables and internal consistency were checked. Primary-source spot checks included Federal Register document 2026-24077, ERCOT December 10 impact report and October operational overview, PJM Manual 19 (rev. 39), AES Ohio's 2027 filing, Duquesne Light's September 2026 filing and the October 9 FERC order with its related docket entry. The other extracted numbers and coding are retained from the supplied materials with their provenance, not certified by an independent source audit. Original EIA workbook/instructions and ERCOT PPTX chart images were not supplied in the replication archive and could not be fully rechecked; numerical transcriptions and workbook behavior should be verified against the exact original files before public deposit. Confirm tariff texts and any later regulatory developments before applying the framework operationally. The original marker-phrase log is historical; it does not prove semantic correctness.

## Author checks before public deposit
- Confirm author name, affiliation, ORCID and correspondence email.
- Confirm the disclosure of AI assistance, the recommendation language, and any required funding/competing-interest statement (not supplied, so no assertion of absence was added).
- Recheck EIA instructions and prototype workbook (including campus and final-design edit checks), the source chart transcriptions and definitions against archived originals; consider a second independent coder.
- Confirm the desired license and archive destination. No DOI, publication, endorsement or peer review is claimed.

# Source check after editorial review: December 30, 2026 (version 0.2.1)

This check used the original documents, including the EIA form, the EIA instructions and the ERCOT presentation files that the editorial review did not have.

- Marker phrases for all 23 entries and all text-searchable numbers were found (`data/processed/qa_report.txt`).
- All 17 ERCOT queue bars were read again at high resolution. Printed parts add to printed totals within 1 MW (`data/processed/ercot_queue_parts_check.csv`).
- EIA workbook: the edit checks for Items 8 and 11, and for Items 13 and 12, are warnings that do not block submission. The Campuses tab has no such comparison.
- The PJM compliance filing of November 9, 2026 (accession 20261109-5217) was confirmed in the Federal Register notice of filings.

Text corrections: removed a leftover sentence in the introduction; rewrote Section II.C; corrected "PJM's October 2026 order" to FERC's order; added that AEP Ohio lists no base distribution demand charge for transmission service; updated the AI statement. The fetch and source-check scripts were restored.

Funding and competing-interest statement added as supplied by the author.

The author reviewed the completeness coding (Figure 2) and the AI statement, had no changes, and approved the preprint for posting on December 30, 2026.
