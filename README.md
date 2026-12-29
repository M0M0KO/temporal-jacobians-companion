# Temporal Jacobians

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat)](#getting-started)
[![Release](https://img.shields.io/badge/release-v0.1.1-286090?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1)
[![Code license](https://img.shields.io/badge/code-MIT-22863a?style=flat)](LICENSE)
[![Data license](https://img.shields.io/badge/data-source%20terms-007973?style=flat)](data/LICENSE.md)
[![Repository size](https://img.shields.io/github/repo-size/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion)
[![Stars](https://img.shields.io/github/stars/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/stargazers)
[![Forks](https://img.shields.io/github/forks/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/forks)

[中文](README.zh-CN.md) · [Main findings](#main-findings) · [Getting started](#getting-started) · [Figures and analyses](#figures-and-analyses) · [Reproduction scope](#reproduction-scope) · [Data availability](#data-availability)

**Manuscript** · *From prediction to mechanism in psychoradiology: validation of recurrent neural networks using temporal Jacobians*

## Overview

If a recurrent model predicts the response to a perturbation, has it recovered the mechanism that generated the observations?

We compared fitted models with the systems that generated their training data. The models passed the tests of perturbation responses, yet they met every recovery criterion in only **3 of 60 simulated cohorts**.

We evaluated behavioural prediction, responses to interventions in the fitted model and recovery of the generating system separately. The interactive page lets readers check the results. The Python tools compute temporal Jacobians and fit event-aligned task-fMRI encoding models.

## Main findings

**Reading Figure 1** · Compare recovery from the known system with recovery from a fitted model. The behavioural analysis asks a separate question about agreement across architectures.

![Reading Figure 1](figures/manuscript/Figure_1.png)

**Source data** · [Recovery](data/panels/figure2a_recovery_rates.csv) · [Cohorts](data/panels/figure3a_3b_a002_cohort_metrics.csv) · [Equivalence](data/panels/figure4b_architecture_equivalence.csv)

| Question | Comparison | Findings and scope |
| --- | --- | --- |
| Can we recover the known system? | We applied the recovery criteria to exact measurements of the generator. | Exact measurements passed the recovery criteria in **60/60** synthetic cohorts. |
| What does perturbation prediction establish? | We assessed response prediction and complete recovery separately in fitted models. | Finite-perturbation R² and sign checks passed, while trained models achieved complete generator recovery in **3/60** cohorts. |
| Were behavioural predictions equivalent? | We compared architecture ensembles on events common to all models. | Across **109 participants and 73,219 common events**, **0/24** architecture-ensemble comparisons met the original equivalence criterion. |

[Study details and supplementary results](docs/analysis-guide.md)

## Getting started

### Environment and commands

From the repository root, install the dependencies in a clean Python environment. Check the files and recalculate the public statistics.

```bash
python -m pip install -r configs/requirements-replay.txt
python -B run.py verify
python -B run.py statistics
```

### Expected output

Recalculate fitted recovery and six Wilson intervals. The 24 equivalence intervals are checked as reported. The statistics and figure commands print their output directories.

### Redraw the manuscript figures

Figures 1, 2, S1 and S2 link to original artwork. The panel guide distinguishes independent redraws from upstream analyses.

```bash
python -B run.py figures
```

To run all three steps together, use `python -B run.py reproduce`. See the [command guide](docs/native-commands.md) for the original workflows.

## Figures and analyses

| Figure | Analysis | Source data | Code |
| --- | --- | --- | --- |
| [Figure 1](figures/manuscript/Figure_1.png) | Intervention fidelity and recovery | [Panel data](docs/panel-guide.md#figure-1) | [Plot script](src/visualization/select_panels.py) |
| [Figure 2](figures/manuscript/Figure_2.png) | Predictive adequacy | [Panel data](docs/panel-guide.md#figure-2) | [Plot script](src/visualization/select_panels.py) · [2A](scripts/plot_capacity.py) |
| [Figure S1](figures/manuscript/Figure_S1.png) | Validation sequence | [Panel data](docs/panel-guide.md#figure-s1) | [Plot script](src/visualization/overview.py) |
| [Figure S2](figures/manuscript/Figure_S2.png) | Known and learned systems | [Panel data](docs/panel-guide.md#figure-s2) | [Plot script](src/visualization/select_panels.py) |

[Code origins and offline checks](docs/origins.md) · Run python -B scripts/plot_capacity.py --out relative.png for the reference-relative version of Figure 2A.

## Reproduction scope

| Reproduction task | Included materials | Additional requirements |
| --- | --- | --- |
| L1 · Redraw figures | [Panel tables](data/panels) · [Plotting code](src/visualization) | Original R layouts require extra inputs |
| L2 · Check statistics | [Rates and interval checks](docs/analysis-guide.md) | Resampling needs original records |
| L3 · Rerun experiments | [Methods and input requirements](docs/study/README.md) | Authorized workflow and frozen inputs |

[Detailed methods, results and limitations](docs/analysis-guide.md)

[Statistical replay and input requirements](docs/replay.md)

## Repository structure

| Path | Contents |
| --- | --- |
| [run.py](run.py) | Check, compute, draw or restore the original layout |
| [configs](configs) | Settings, environment and path map |
| [src](src) | Methods, statistics and plotting code |
| [scripts](scripts) | Workflow tools and original entry points |
| [data](data) | Released inputs and reference values |
| [figures/manuscript](figures/manuscript) | Manuscript artwork |
| [figures](figures) | Available figures or independent previews |
| [tests](tests) | Layout checks and original test suite |
| [docs](docs) | Panel guide, methods and access conditions |

[Path map](configs/paths.csv) · [Running original commands](docs/layout.md)

## Data availability

Public tables and summary fields come from [the original code and data repository at commit 6233df2](docs/study/README.md#offline-access). To regenerate the page, follow the [native browser commands](docs/native-commands.md#environment-and-commands).

[Earlier release · v0.1.0](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.0) · [Latest release · v0.1.1](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1) · [Data sources and terms](data/LICENSE.md) · [All downloads](DOWNLOADS.md)

## Citation

For the software, cite Jiatao Yan, [v0.1.1](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1), using [CITATION.cff](CITATION.cff). If you use a different [tag or commit](docs/replay.md#version-history), cite that revision.

First release · 2026-11-26 UTC

## License

The authors’ code is available under the [MIT License](LICENSE). See the [terms for data and figures](data/LICENSE.md). Third-party materials retain their original terms.

## Contact

For questions about reproduction, please open an [issue](https://github.com/M0M0KO/temporal-jacobians-companion/issues) with the software version, command, relevant figure or analysis and observed output. Please omit personal data and restricted materials.
