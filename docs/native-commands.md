# Native commands

[README](../README.md)

Run `python -B run.py prepare --out ../native` from the repository root, then change to `../native`. References to the root in the original commands below mean the restored directory. Training and external inputs are outside the default workflow.

### Explore the results in a browser

[Open the companion](https://m0m0ko.github.io/temporal-jacobians-companion/), or download the [source ZIP](../DOWNLOADS.md) and open [index.html](../index.html) locally.

| Button | What runs |
| --- | --- |
| Recompute recovery summary | Reads the exact-system counts and independently reapplies the five criteria to fitted cohorts |
| Check equivalence intervals | Compares all 24 archived intervals with the margin and displays the original decisions alongside |
| Run example | Simulates a two-state system, compares predicted and recomputed finite changes and checks invariance under an affine state-coordinate change |

The 90% interval must lie within ±0.005 nats per event. The original decision additionally required the protocol reference and a Holm-adjusted TOST p-value below 0.05. All 24 fail the interval criterion. The page displays the archived decisions and does not recompute participant bootstraps or adjusted p-values. See the [inference source and access instructions](../docs/study/README.md#offline-access).

### Environment and commands

Use Python 3.10+ in the root of this checkout or extracted ZIP. [v0.1.0](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.0) preserves the earlier release. Use this revision locally for the new checks.

```bash
python build_browser.py
python -m pip install ".[fmri,plots]"
python -m unittest discover -s tests -v
python plot_panels.py panels.svg
temporal-jacobians demo --output demo-output
```

### Expected output

The example generates simulated parcel time series, estimates trial betas, computes geometry features from a known two-state system and compares two encoders on three held-out simulated participants. The simulated signal is constructed to covary with the geometry feature to demonstrate the workflow.

| Output | Contents |
| --- | --- |
| `predictors.csv` | Events, participants and predictors |
| `betas.npz` | Event betas, event IDs and parcel IDs |
| `holdout.txt` | Held-out simulated participants |
| `encoding.json` | Encoder comparisons and participant-level results |

### Use your task-fMRI data

**After installation, switch to an approved, access-controlled directory outside the repository before running these commands.** Keep images, participant and event IDs, predictors, held-out participant lists, individual predictions, scores and all run outputs there. Never add them to the public repository or its issues.

Prepare a preprocessed 4D BOLD NIfTI, a same-grid 3D integer label atlas, BIDS `events.tsv` and the TR in seconds. Estimate event-wise parcel betas, then compare a baseline encoder with an encoder that adds Jacobian features.

```bash
temporal-jacobians bold --bold sub-01_preproc_bold.nii.gz --atlas atlas_in_bold_grid.nii.gz --events sub-01_events.tsv --tr 1.5 --run-id sub-01_task-flanker_run-1 --output run1.npz
temporal-jacobians compare --betas run1.npz run2.npz run3.npz run4.npz --predictors predictors.tsv --holdout holdout.txt --baseline task_indicator reaction_time --features g00 g01 g11 --alpha 100 --output comparison.json
```

The second command uses multiple prepared runs and a predictor table. See the [task-fMRI guide](../docs/task-fmri.md) for fields, exact event matching, confounds, censoring and the Python interface.

Events are matched by ID. Models are fit on development participants and scored on distinct held-out participants, with participant-level intervals. Fix regularization, feature definitions and state covariance before opening held-out results. Preprocessing, registration, atlas coverage and QC belong to the data-analysis workflow.

### Redraw the manuscript figures

All links to plots open one independent redraw. Its labels retain the historical source-table identifiers. The panel index maps them to the figure sequence here.

```bash
python study/verify_tables.py
python plot_panels.py panels.svg
```

