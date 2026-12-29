# Study details and supplementary results

[README](../README.md) · [Panel data](panel-guide.md) · [Commands](native-commands.md)

Figures 1, 2, S1 and S2 link to original artwork. The panel guide distinguishes independent redraws from upstream analyses.

[Training and R figures · source verification and inputs](../docs/study/README.md)

The human evidence comes from behavioural records. The [browser](https://m0m0ko.github.io/temporal-jacobians-companion/) uses the [archived summaries](../data/aggregates/analysis_summary.json). The task-fMRI example uses simulated data.

## Analysis details

The [page builder](../scripts/build_browser.py) uses only the standard library. It checks each condition and dimension, verifies 95% Wilson intervals against the counts, checks replicate identities and compares fitted recovery with the archived summary before replacing the page. Open `index.html?selftest` and inspect `document.documentElement.dataset.selftest` for `pass`.

[plot_panels.py](../src/visualization/plot_panels.py) generates one editable SVG from the same validated tables. Choose a new file name on each run. This independent redraw covers the four panels below, with deterministic horizontal offsets in 3b. The [original R workflow and access instructions](../docs/study/README.md#offline-access) describe the original layouts and requires additional frozen inputs for the full figures. The synthetic recovery cohorts were a study benchmark. The two-state and imaging demonstrations illustrate the software separately.

| Figure or analysis | Comparison | Code and sources |
| --- | --- | --- |
| Figure S2A | Check recovery rates | [index.html](../index.html) · [figure2a_recovery_rates.csv](../data/panels/figure2a_recovery_rates.csv) |
| Figure 1A–B | Compare overlap, finite-effect prediction error and sign accuracy by cohort | [analysis_summary.json](../data/aggregates/analysis_summary.json) · [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) |
| Figure 2B | Check behavioural equivalence across architectures | [index.html](../index.html) · [figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv) |

The previews show 1A–B, 2B and S2A. [Diagnostics](../figures/previews/diagnostics.svg) cover 1C and S2B–D. The S1 preview is independent. See the capacity script for relative or absolute losses in 2A.

## Evidence and limits

| Analysis | Included here | Additional inputs |
| --- | --- | --- |
| Checks of archived results | Frozen source tables, decision rules and browser companion | Full fitting and participant resampling use the original analysis inputs |
| Two-state and task-fMRI demonstrations | Generated data and runnable examples | No human imaging required |
| Encoding with new task-fMRI data | Event estimation, Jacobian features and participant-held-out comparison | QC-approved images, atlas, events, predictors and predefined roles |

[Methods](../docs/task-fmri.md) · [Reproduction guide](../README.md#getting-started) · [Data sources](../README.md#data-availability) · [Downloads](../DOWNLOADS.md)

## Sources, citation and terms

[Terms for derived data and third-party materials](../data/LICENSE.md)

Code and software documentation are available under the [MIT License](../LICENSE). Archived results in [source-data](../data) and their copies embedded in [index.html](../index.html) retain the terms of their original source.

For the study, cite the manuscript title at the top of the [README](../README.md).

The table uses the figure numbering in the paper. The source filenames retain the earlier numbering (2a → S2A, 3a–b → 1A–B, 4b → 2B).

[Code provenance and panel 2A](origins.md)
