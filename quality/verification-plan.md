# Documentation verification plan

**Status:** Not executed against the current live deployment. Proposed verification protocol.  
**Test input:** fictional or de-identified examples only.

| ID | Claim or requirement | Test procedure | Expected result | Status |
|---|---|---|---|---|
| PP-01 | Editor accepts a prompt | In guest mode, enter a short non-sensitive prompt | Text can be entered and revised | Pending live retest |
| PP-02 | Rule-based feedback | Enter a prompt and invoke or observe feedback as appropriate | Structured feedback displayed | Pending live retest |
| PP-03 | Separate AI analysis | Use control where available | Separate analysis appears or limitation reported | Pending live retest |
| PP-04 | Assessment dimensions | Inspect criteria | Six documented dimensions | Pending live retest |
| PP-05 | Categories | Inspect category options | Six documented categories | Pending live retest |
| PP-06 | Scale | Inspect result | 0–5 scale confirmed or document amended | Pending live retest |
| PP-07 | Reset | Copy sample, then use New prompt | Fresh task possible | Pending live retest |
| PP-08 | Account gating | In guest mode, inspect history and progress | Account requirement confirmed or guide corrected | Pending live retest |
| PP-09 | Localization | Inspect Swedish and English options | Both available or guide corrected | Pending live retest |
| PP-10 | Documentation validity | Run full map validation in Oxygen | No errors; warnings reviewed | Pending Oxygen validation |
| PP-11 | PDF | Build map to PDF and inspect every page | Topics and diagram present; layout readable | Pending build |
| PP-12 | HTML | Build map to HTML5; open navigation and links | Topics, navigation and links work | Pending build |
| PP-13 | Privacy | Review source, screenshots and example data | No confidential or personal information | Pending owner review |
| PP-14 | Content reuse | Inspect task output for shared privacy paragraph | Reused paragraph resolves correctly | Pending build |

## Evidence record (do not fabricate)

For every test, record date, browser/editor version, input, observed behavior, pass/fail, evidence location and corrective action. Keep sanitized screenshots only when permitted.

## Source and terminology checks

- Confirm headings and IDs are unique within each topic.
- Confirm map entries, figures, cross-references and conrefs resolve.
- Check every instructional step against the current UI.
- Do not claim a known backend, provider, data retention rule, or AI accuracy without source evidence.
- Keep the 0–5 scale and six observed labels consistent across the publication.
- Use actual dates.

## Review and sign-off record

Reviewer: __________  
Date: __________  
Application version or observation date: __________  
Oxygen version: __________  
Validation result: __________  
PDF/HTML inspected: __________  
Outstanding findings: __________  
Release approval: __________
