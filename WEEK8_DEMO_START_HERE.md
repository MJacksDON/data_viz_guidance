# Week 8 demonstration candidate: W8-DEMO-RC1

Use the exact commit linked in the delivery message. Download that commit's complete repository ZIP, extract it, and keep this copy for rehearsal. A branch can change; the commit identifies the selected version.

## Open the saved demonstration first

Open `review/WEEK8_DEMO.html` from the extracted folder in your browser. Keep the folder structure intact. It displays all twelve ACS figures and links to matching tables, CSVs, source code, the recorded execution and review evidence. It works without a Census API request. The `.md` guidance links open source files locally; use the sponsor site separately for the currently published guidance.

The full repository also retains the original Census illustrations at their original paths. The standalone ACS gallery is a presentation aid, not a replacement for the guidance pages or evidence of sponsor-site deployment.

Suggested rehearsal route: ten-example overview → Histogram data and interpretation → Uncertainty estimate/MOE → one corrected chart → matching table and code → original executed notebook and current validation record. The interactive Histogram lab and unfinished Uncertainty interaction are outside this branch; this candidate demonstrates the static toolkit.

## Colab: use the corrected generator when rerunning

1. Open `ACS_Examples_Builder/RUN_ALL_ACS_EXAMPLES.ipynb` in Colab (upload the notebook or use Colab's GitHub tab with the pinned commit URL).
2. Use a fresh runtime so an older extracted repository is not selected.
3. Run the setup cell and upload the complete repository ZIP from this selected commit when prompted. Do not upload `original_results.zip` as the project ZIP.
4. Run the dependency cell, then enter your own activated API key in the hidden prompt. It stays in the session environment; no key belongs in code or GitHub.
5. For a short live demonstration, change `ONLY_PAGES` to `["bubble_chart"]`. Rehearse a full ten-job run separately; keep its results ZIP if completed.
6. Read the status table and inspect the generated figures. Newly generated outputs remain `generated_unreviewed` until reviewed.

The saved ten-job success belongs to the supplied November 30 Colab run. The corrected code was subsequently replayed from saved values without another live API query. Do not relabel the old notebook as execution of this exact commit.

## Corrections and checks

- Bubble population-key symbols are separated, retaining proportional areas.
- Hispanic-origin legend is above the bars; percentages are directly labeled.
- Both stacked-area figures reserve footer space, place the legend above the plot, and use a common zero-based population scale.
- Bubble/Scatter execution fields distinguish completed API use from local-file input.
- Nested Categories includes the full 24-column raw-count export and a matching headed table.
- `python review/rebuild_reviewed_acs_layouts.py` redraws the four layouts from the checked-in CSVs using the same generator functions. It verifies that source CSV hashes stay unchanged.
- `python review/check_supplied_acs_data.py` runs the 24 saved-value checks.
- `python -m unittest discover -s review/tests -p "test_*.py"` checks export replay, invalid inputs, notebook preflight and execution metadata with mocked API cases.
- `python review/check_toolkit_delivery.py --check-cli` checks ten pages, linked files and command startup.

## Evidence and remaining acceptance work

Original run: `review/evidence/validation_20261201_034300_389013_UTC/`. The original results ZIP and executed notebook are preserved unchanged. `original_output_review.json` records the defects observed before correction. Current layout replay: `review/ACS_LAYOUT_REVIEW.json`. Current arithmetic: `review/ACS_DATA_CHECKS.json`.

This is the demonstration candidate for rehearsal. Sponsor-site publication, full rendered-page accessibility/assistive-technology review, independent maintainer task outcomes, source/inflation-factor verification, required R coverage and sponsor acceptance remain separately tracked. Generated labels and passing arithmetic do not establish Section 508 conformance.
