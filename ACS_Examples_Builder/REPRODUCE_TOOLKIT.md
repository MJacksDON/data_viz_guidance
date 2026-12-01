---
layout: default
title: Reproduce the Census toolkit
permalink: toolkit-reproduction.html
---

# Reproduce the ten-page Census Visualization Implementation Toolkit

The ten assigned pages retain their original illustrations and add ACS examples. The all-example runner also contains **Small Multiples**, a supplementary job outside the ten-page denominator. The interactive Histogram lab is a separate component and is not present in the inspected repository baseline.

## 1. Start from a complete repository

Clone or download the branch under review and keep its directory structure. Open a terminal in the repository root, where `_config.yml`, `assets`, `review`, and `ACS_Examples_Builder` are located. Use Python 3.10 or later.

```bash
python -m pip install -r ACS_Examples_Builder/requirements.txt
python ACS_Examples_Builder/build_acs_examples.py --dry-run
```

A dry run lists jobs without requesting data. It does not prove API access or successful chart generation. Use `python3` instead of `python` if required by your installation.

## 2. Generate one example using the Census API

Supply your own activated `CENSUS_API_KEY` through your environment, a secure prompt, or notebook secret facility. Do not save the key in source, command history, screenshots, logs, notebooks, or manifests. The runner uses the API; local-file alternatives are described below.

```bash
python ACS_Examples_Builder/build_acs_examples.py --only scatter_plot --output-root ./toolkit_runs/scatter_plot
```

Replace `scatter_plot` with the selected job below. Use a new output directory for every run so previous files cannot be mistaken for newly generated results.

| Page | Runner job | Expected PNG filename(s) |
|---|---|---|
| Visualizing Uncertainty | `uncertainty` | `uncertainty_acs.png` |
| Nested or Non-Mutually Exclusive Categories | `nested_categories` | `nested_b03002.png`, `nested_dp03.png` |
| Area Chart | `area_chart` | `area_chart.png` |
| Boxplot | `boxplot` | `boxplot_acs.png` |
| Bubble Chart | `bubble_chart` | `bubble_chart.png` |
| Histogram | `histogram` | `histogram_acs.png` |
| Line Graph | `line_graph` | `linegraph_acs_income.png` |
| Population Pyramid | `population_pyramid` | `population_pyramid_acs.png` |
| Scatter Plot | `scatter_plot` | `scatter_plot.png` |
| Stacked Area Chart | `stacked_area` | `stacked_area_florida.png`, `stacked_area_georgia.png` |

For each run, inspect:

- `toolkit_runs/<job>/outputs/<job>/`: original generated files and execution log.
- `toolkit_runs/<job>/assets/examples/<job>/`: generated copies prepared for review.
- `toolkit_runs/<job>/execution_status.csv` and `execution_manifest.json`: recorded outcomes.
- `toolkit_runs/<job>/MARKDOWN_IMAGE_SNIPPETS.md`: draft image references.

The runner requires each job's expected PNG files before recording generation. A `generated_unreviewed` result still needs source, numerical, layout, and accessibility review. Generation does not automatically replace the website's saved figures or reviewed HTML tables. Some published layouts were subsequently adjusted by `review/rebuild_reviewed_acs_layouts.py`; read its instructions before refreshing those assets.

## 3. Run exactly the ten assigned jobs

```bash
python ACS_Examples_Builder/build_acs_examples.py --only uncertainty nested_categories line_graph area_chart bubble_chart scatter_plot population_pyramid boxplot stacked_area histogram --output-root ./toolkit_runs/assigned_ten --continue-on-error
```

Without `--only`, the runner also executes Small Multiples. Report ten-page coverage and ten-job reproduction separately from this supporting example. Record Python/library versions, source/ref, environment, successful jobs, failures, and assistance. A maintainer-led run is separate from an automated replay.

### If the notebook reports Invalid Key

An HTTP 200 response can still contain an HTML page titled `Invalid Key` rather than Census data. Check the registration link in your Census API-key email and copy only the key code, without quotes or an activation URL. The notebook's key cell now prompts for a fresh value, trims surrounding whitespace, and tests one Florida B19013 request before enabling the ten chart jobs. Rerun that cell after correcting the key. A successful preflight verifies only this small request, not complete chart generation. Do not share credentials, include them in source, or paste request URLs containing a key into public logs.

## 4. Check the saved numerical evidence without API access

```bash
python review/check_toolkit_delivery.py --check-cli
python review/check_supplied_acs_data.py
python -m unittest discover -s review/tests -p "test_*.py"
```

The first command checks ten-page file references and the Python command-line entry points. The second recalculates the existing saved-data arithmetic checks and writes `review/ACS_DATA_CHECKS.json`; it makes no API request. The unit tests use explicitly synthetic temporary category inputs to test export completeness and rejection of inconsistent partitions. They are not Census evidence or participant results.

The saved Nested Categories CSV predates the raw-count export correction. Its percentages can be checked, but the omitted raw B03002 child counts and DP03 counts prevent a complete source-count audit. The corrected generator retains those fields on **new runs**. Regenerate and review a new export before replacing the website's saved CSV, reviewed table, or figures.

## 5. Use local inputs when appropriate

The individual scripts support CSV/Excel inputs and Python DataFrames; these modes do not request Census data. Follow their schemas:

- [Bubble Chart and Scatter Plot](examples/python/01_bubble_scatter/README.md)
- [Time-series charts](examples/python/02_time_series/README.md)
- [Uncertainty, Nested Categories, Population Pyramid](examples/python/03_components/README.md)
- [Boxplot and Histogram](examples/python/04_distributions/README.md)

The static Boxplot and Histogram saved county inputs can be replayed directly using the distribution README. Other published result tables may need an explicit schema conversion to serve as input. Do not silently relabel a result table as a raw extract. Local input provenance, units, year, geography, denominators, and uncertainty remain the analyst's responsibility.

The `ACS_Examples_Builder/RUN_ALL_ACS_EXAMPLES.ipynb` notebook provides a packaged API workflow. Open it with the complete updated repository, then restart the kernel and run the cells in order. Project discovery supports the repository root, the builder folder, or a repository ZIP extracted one level beneath the working directory; Colab can prompt for the complete repository ZIP when needed. The hidden API-key prompt is retained. The default selection runs exactly the ten assigned jobs, with Small Multiples available only by changing the selection. Each execution creates a new UTC-timestamped folder under `ACS_Examples_Builder/toolkit_runs/` and a matching results ZIP beside that folder, preserving earlier runs. Keep the executed notebook, status CSV, manifest, logs, and generated files as evidence; generation remains unreviewed until the required checks are completed. Previously referenced per-chart notebooks and R counterparts are not bundled in these four Python folders. Verify required R coverage with the sponsor.

## 6. Review the rendered site and hand off the contribution

A GitHub Markdown preview does not evaluate Jekyll Liquid expressions. Review the built GitHub Pages site under its configured base path. Check original and ACS figures, readable tables, download links, noncolor distinctions, contrast, zoom/reflow, keyboard operation where relevant, and screen-reader behavior. A nonempty image description or successful site build is only one check.

Record findings by page, commit, expected behavior, observed result, reviewer, correction, and retest. See [the ten-page readiness record](../review/TOOLKIT_READINESS.md). Sponsor acceptance, independent reproduction, manual accessibility review, and code execution remain distinct outcomes.
