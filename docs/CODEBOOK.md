# Codebook for data/processed/crosswalk.csv

*Plain meaning: what each column holds. You do not need to edit it.*

| Column | Meaning |
|---|---|
| id | Row code. D design, Q requested, C contracted, M metered |
| family | One of the four concepts |
| publisher, term | Who uses the measure, and what they call it |
| source | Key in code/sources.py |
| pinpoint, page | Where in the document; page is the PDF page |
| meaning | Our paraphrase |
| boundary | Where on the site the MW applies |
| basis | Design, request, approval, contract, forecast or measurement |
| peak_rule | Time window and how peaks combine |
| unit, threshold | Unit, and size cutoff if there is one |
| anchor | Short marker phrase the QA step searches for |
| status | primary_checked means the row was drafted from the source document itself |
| url | Link to the source |

Other files: `pjm_capacity_demand.csv` (filed totals and our ratio), `threshold_translation.csv` (Table 4), `worked_example.csv` (Section 5), `qa_report.txt`.

The `primary_checked` status reflects the initial source extraction, not an independent verification during editorial revision. See `REVIEW_NOTES.md`. The threshold translations are hypothetical one-site scales, not legal crosswalks between eligibility criteria. The original source QA log is retained in `docs/initial-source-qa-log.txt`.
