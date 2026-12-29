# Figures and analyses

[README](../README.md)

Figures 1, 2, S1 and S2 link to original artwork. The Python redraws use the [three public tables](../data/panels). The [archive comparison](origins.md) checked 13 source files and 13 tables after line-ending normalisation. The original R plots, model fitting and resampling require a separately authorised checkout and frozen inputs for A002 and A003 development. The later fMRI workflow cannot establish the main experiment’s execution version.


## Figure 1

[Figure 1](../figures/manuscript/Figure_1.png) · [Redraw](../figures/previews/Figure_1.svg) · [Plot script](../src/visualization/select_panels.py)

**Intervention fidelity and recovery**

| Panel | Measure and selection | Inputs | Plot or check |
| --- | --- | --- | --- |
| 1A | A002 overlap × clipped 1 − R² | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| 1B | A002 finite_sign_accuracy by true dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| 1C | Exact dimension and rank, overlap ≥ 0.8, complete recovery ±1 | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |

## Figure 2

[Figure 2](../figures/manuscript/Figure_2.png) · [Redraw](../figures/previews/Figure_2.svg) · [Plot script](../src/visualization/select_panels.py)

**Predictive adequacy**

draw() · archive 4b shows all 24 contrasts. The closest 6 form a subset. Panel A uses the independent capacity script below.

[figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv)

[plot_panels.py](../src/visualization/plot_panels.py)

| Panel | Measure and selection | Inputs | Plot or check |
| --- | --- | --- | --- |
| 2A | 24 losses relative to GRU-64. Absolute values require the original capacity and reference mean tables | [CSV](../data/panels/figure4b_architecture_equivalence.csv) | [plot_capacity.py](../scripts/plot_capacity.py) |
| 2B | All 24 intervals vs ±0.005, expanded view of the six closest | [figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv) | [draw()](../src/visualization/plot_panels.py#L17) |

## Figure S1

[Figure S1](../figures/manuscript/Figure_S1.png) · [Plot script](../src/visualization/overview.py)

**Validation sequence**

The [independent diagram](../figures/previews/overview.svg) summarizes the workflow.

[README.md](study/README.md)

| Panel | Measure and selection | Inputs | Plot or check |
| --- | --- | --- | --- |
| S1 | Workflow only | — | [overview.py](../src/visualization/overview.py) |

## Figure S2

[Figure S2](../figures/manuscript/Figure_S2.png) · [Redraw](../figures/previews/Figure_S2.svg) · [Plot script](../src/visualization/select_panels.py)

**Known and learned systems**

| Panel | Measure and selection | Inputs | Plot or check |
| --- | --- | --- | --- |
| S2A | Exact and fitted counts by dimension, Wilson 95% | [figure2a_recovery_rates.csv](../data/panels/figure2a_recovery_rates.csv) · [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| S2B | A002 output_influence_overlap | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |
| S2C | A002 selected_minimal_dimension × true_dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |
| S2D | A002 recovered_j_rank × true_dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |

[Code provenance and panel 2A](origins.md)
