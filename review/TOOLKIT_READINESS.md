---
layout: default
title: Ten-page toolkit readiness
permalink: toolkit-readiness.html
---

# Ten-page toolkit readiness and handoff

## Current Week 8 demonstration candidate

The supplied November 30, 2026 Colab run (December 1, 03:43 UTC) generated ten jobs with zero failures and twelve PNGs. Its complete Nested Categories export supports eight additional raw-count checks; the repository verifier now passes 24 checks. The original executed notebook and results ZIP are preserved in `review/evidence/validation_20261201_034300_389013_UTC/`.

The four observed layout defects have been corrected in the chart generators and the saved demonstration figures. CSV hashes did not change during layout replay. Bubble/Scatter execution metadata now reflects the actual source mode. Matching guidance provenance, reviewed tables and notebook links have been refreshed. See [the demonstration instructions](../WEEK8_DEMO_START_HERE.md) and [offline gallery](WEEK8_DEMO.html).

PR #15 was merged into the sponsor repository before the later notebook and output corrections. This demonstration candidate is a subsequent fork version; it does not establish sponsor-site deployment. Analyst Colab execution is complete; unfamiliar-maintainer reproduction, rendered-page accessibility/assistive-technology review, required R coverage and final sponsor acceptance remain open. The sections below retain the earlier readiness history; statements about the old missing raw fields and PR submission are historical.

## Historical Week 7 baseline and scope

This follow-up starts from sponsor commit `1d863434f33b825ba02692e64f8bd2b9ac9ac2af`. Maya's initial ten-page contribution was merged in [PR #11](https://github.com/emolfino-census/data_viz_guidance/pull/11), merge commit `5df855a2766f2af6838538b3865b163b86e733a0`. All ten assigned page blobs at the inspected sponsor baseline match the merged contribution. Newer shared site/team changes are retained by starting from sponsor main.

The baseline contains 28 original illustrations plus 12 ACS figures, corresponding Python sources, data downloads, and reviewed HTML tables. Static inspection found the inventoried files present and image descriptions nonempty. This does not establish rendered readability, accurate alternatives, or accessibility conformance.

## Page-by-page status

| Assigned page | Source and saved assets | Image-description presence | Page-specific execution instructions | Independent API rerun and manual page review |
|---|---|---|---|---|
| Visualizing Uncertainty | Present | Present | Recipe added | Pending |
| Nested or Non-Mutually Exclusive Categories | Present | Present | Recipe added | Pending |
| Area Chart | Present | Present | Recipe added | Pending |
| Boxplot | Present | Present | Recipe added | Pending |
| Bubble Chart | Present | Present | Recipe added | Pending |
| Histogram | Present | Present | Recipe added | Pending |
| Line Graph | Present | Present | Recipe added | Pending |
| Population Pyramid | Present | Present | Recipe added | Pending |
| Scatter Plot | Present | Present | Recipe added | Pending |
| Stacked Area Chart | Present | Present | Recipe added | Pending |

## Corrections in this contribution

- Add repository-root run recipes and a common reproduction guide covering all ten jobs.
- Correct the four Python-family READMEs: working directories, scatter filename, distribution paths, and references to unbundled notebooks/R scripts/test files.
- Reconcile the builder README with the saved generated assets and historical run evidence.
- Correct expected runner filenames and require the expected PNG outputs before recording generation.
- Preserve raw B03002 and DP03 counts, and available geography/year fields, in new Nested Categories exports. Keep the existing published CSV unchanged until a reviewed new run is available.
- Add automated source/reference, CLI-startup, saved-data arithmetic, export-regression, and build checks. Read their actual Actions results; the presence of a workflow is not a passing run.
- Freeze Histogram feature expansion. The separate interactive Histogram lab and the planned Uncertainty interaction are not part of this branch.

## Observed numerical evidence

Thirteen fresh grouped arithmetic checks over the current GitHub CSV contents passed in a separate JavaScript calculation. They cover uncertainty endpoints; Bubble/Scatter poverty ratios and income agreement; Line Graph estimate/MOE conversion multiplication; Area Chart intervals; Stacked Area partitions; Pyramid percentages and total; Nested Categories derived percentage ranges/partition; Boxplot quantiles/whiskers/outliers; and Histogram membership/frequencies.

This evidence checks saved-file arithmetic. It does not execute the Python scripts, independently authenticate Census values, verify the source inflation factors, or demonstrate participant understanding. See [TOOLKIT_SOURCE_AUDIT.json](TOOLKIT_SOURCE_AUDIT.json) for the source blob identities and check names. The existing 16-check Python verifier is retained for actual execution in CI or the maintainer environment.

## Executed validation

[Actions run 46556820110](https://github.com/MJacksDON/data_viz_guidance/actions/runs/46556820110), implementation commit `106341ccf9f6cdc20df81878646a4fe3a8af3d1b`, passed Python compilation, ten-page references and CLI startup, all 16 existing saved-data checks, two Nested Categories export/replay and invalid-partition tests, and the Jekyll build. The branch adds generated-page/link checks as a follow-up; consult its latest Actions result. Automated replay does not establish independent human use, fresh API retrieval, or accessibility conformance.

The sponsor PR creation attempt returned GitHub HTTP 403. [Submission text and the comparison link](PULL_REQUEST_DESCRIPTION.md) are prepared; sponsor PR submission remains pending.

## Priority acceptance work

| Priority | Item | Required completion evidence |
|---|---|---|
| 1 | Regenerate Nested Categories raw counts | A fresh export with complete raw fields; partition, denominator, and overlap checks; reviewed figure/table agreement before replacing published assets |
| 1 | Independently run all ten assigned jobs | Actual environment and commit, ten-job status/logs, failures, review and corrections; API key excluded |
| 1 | Review all ten rendered pages | Figures, meaningful alternatives, tables/downloads, source period/units, noncolor distinctions, contrast, zoom/reflow and screen-reader findings; keyboard checks where applicable |
| 1 | Resolve required R coverage | Sponsor decision, required scripts, actual execution and numerical comparison; other contributors' R files do not establish parity for these examples |
| 2 | Observe maintainer use | Locate guidance, retrieve matching data/source definitions, run and check one example; record attempts, assistance and outcomes |
| 2 | Close sponsor comments | Actual PR decision, accepted commit, remaining issue owners and handoff responsibilities |
| Later bounded enhancement | Histogram/Uncertainty interaction integration | Separate reviewed component, full-site behavior and accessibility evidence before claiming deployment |

## Three review scenarios

1. **Distribution implementation:** inspect Boxplot/Histogram county definitions and regenerate a static example with matching counts/summaries. Keep county-median interpretation distinct from household incomes.
2. **Reproduction and maintenance:** follow a page recipe from a clean environment, locate the expected outputs, compare an expected value, and record all assistance.
3. **Statistical components:** check Uncertainty interval arithmetic and Nested Categories partition/overlap definitions. Use the currently delivered static figures; describe unfinished interactions at their actual stage.

For each scenario record inputs, expected output, observed output, annotated execution screenshots, findings, corrections, and retest. Score interpretation separately from command execution.

## Week 7 and Week 8 reporting

Keep the existing denominators: ten assigned pages for draft contribution coverage, ten assigned jobs for independent reproduction, and successful/attempted maintainer tasks. Report historical generation, automated checks, participant tasks, accessibility review, and sponsor acceptance separately. Do not infer a new completion percentage from file counts.

The Week 7 Census template requires the Weeks 5–6 review, tools, sponsor/peer communication, transition progress, questions, and Week 8 next steps. Add the scenario evidence without inventing AI/model functionality. Week 8 consolidates findings, ethics/privacy/security, KPI results, lessons, recommendations, the narrated presentation, and Appendix A transition/knowledge transfer.

## Handoff instructions

Start with [REPRODUCE_TOOLKIT.md](../ACS_Examples_Builder/REPRODUCE_TOOLKIT.md). Record the accepted commit and actual validation run URLs. Keep the saved-data API provenance and statistical limitations with each example. Update the figure, downloadable data, descriptive text, reviewed HTML table, and review record together when refreshing a result. Source code generation does not automatically update the published tables.

Open limitations remain until their evidence is attached. The baseline sponsor Jekyll workflow succeeded at [run 46457732670](https://github.com/emolfino-census/data_viz_guidance/actions/runs/46457732670); that result applies to the inspected baseline, not this follow-up branch. Full Section 508 conformance is not established by this record.
