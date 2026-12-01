# Sponsor pull request submission

Creating the sponsor pull request through the connected app returned GitHub HTTP 403 (resource not accessible by integration). The changes are committed to Maya's fork. Open the comparison below while signed into GitHub and create a **draft pull request** for sponsor review.

[Open sponsor comparison](https://github.com/emolfino-census/data_viz_guidance/compare/main...MJacksDON:maya-toolkit-week7-readiness?expand=1)

- Base repository: `emolfino-census/data_viz_guidance`
- Base branch: `main`
- Head repository: `MJacksDON/data_viz_guidance`
- Compare branch: `maya-toolkit-week7-readiness`
- Title: **Document and validate reproduction across the ten ACS guidance pages**

## Description to copy

Developers following the ten ACS guidance pages now get page-specific run commands and a shared guide with working directories, inputs, expected outputs, and review limits. Corrects stale README paths and references to unbundled files, requires each runner job's expected PNG outputs, and preserves raw B03002/DP03 counts in new Nested Categories exports.

Validation: [Actions run 46556820110](https://github.com/MJacksDON/data_viz_guidance/actions/runs/46556820110) passed Python compilation, ten page/reference and CLI-startup checks, all 16 existing saved-data checks, two category export/replay and invalid-input tests, and the Jekyll build. Follow-up validation on the branch also checks generated page and delivery-link existence.

Remaining: regenerate and review the older published Nested Categories export/table; independently rerun all ten API jobs; complete rendered-page and assistive-technology review; resolve required R coverage and maintainer tasks. Histogram and Uncertainty interactions remain separate enhancements.

## Review evidence

The initial validated implementation commit is `106341ccf9f6cdc20df81878646a4fe3a8af3d1b`. Subsequent documentation and built-link checks are recorded in this branch's [Actions history](https://github.com/MJacksDON/data_viz_guidance/actions?query=branch%3Amaya-toolkit-week7-readiness). Use the latest completed run and accepted commit in the final handoff.

A pushed branch is not a submitted or merged sponsor pull request. Record the actual PR number, URL, review decision, and merged commit after submission and review.
