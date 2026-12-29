# Historical training and figure workflow

[Original commands run in the prepared directory · 原工程命令在还原目录执行](../layout.md)

The companion's [four-panel redraw](../../src/visualization/plot_panels.py) runs on public summaries. The original Python and R programs belong to a separate source release. Obtain an authorized checkout or archive from the source maintainers at the revision in [source.json](../../configs/study/source.json). The historical GitHub URL returned 404 during verification. Its software license was pending at that revision. This companion does not relicense it.

## Offline access

The three [public tables](../../data) and [four-panel redraw](../../src/visualization/plot_panels.py) work without the upstream repository. Run `python study/verify_tables.py` to compare their SHA-256 digests with the original tables after normalizing Windows line endings.

For the original workflow, ask the source maintainer for an authorized archive of revision **6233df2584e2176fe65794a3b741c8bda2c98605**. Historical repository identifier: `pwa209/Temporal-Jacobians-predict-fitted-model-interventions-without-recovering-known-latent-dynamics`. The companion is independently maintained and has a different Git history.

From the prepared directory, run `python study/verify_tables.py /path/to/original` to also check all 13 historical figure tables under `manuscript/source-data`. For inference see `src/tiny_rnn_jlens/inference.py` lines 291–326. For the full layout see `analysis/run_manuscript_analysis.R`. Table checks cannot establish that the training inputs are complete.

### 1. Check the code

From this repository run `python study/check.py /path/to/original`. The check reads only the listed Python modules and R script and normalizes CRLF. It does not validate data, execution settings or the rest of the checkout.

### 2. Inspect the training plan

In an isolated environment with the original dependencies (including NumPy and PyTorch), from the authorized source root:

```bash
export PYTHONPATH="$PWD/src"
python -m tiny_rnn_jlens.cli list
python -m tiny_rnn_jlens.cli run --config "$PRIVATE/study.json" --dry-run
```

Use an absolute private workspace for project_root and an approved canonical JSONL for data.source_events. Each event requires event_id, participant_id, dataset, task, success and response_present. Check preprocessing, folds, seeds and hashes against the original configuration. Obtain source datasets through [OpenNeuro](https://openneuro.org/) under their individual permissions and approved versions (ds004636, ds002785, ds002790, ds005237). Raw downloads alone do not supply the event mapping or frozen study.json. Request those separately. Keep participant material outside Git.

The CLI spans discovery, canonicalization, synthetic recovery, tiny RNN fits, Jacobians, neural analyses, inference and reporting. For an authorized fit on prepared inputs, use the same run command with --stage tiny_rnn in place of --dry-run. A successful plan does not verify a fit.

### 3. Historical figures 2–5

In a fresh private workspace, place the authorized FETCH_MANIFEST.json and original a002 and a003-development inputs under manuscript/frozen-results, following required_inputs in analysis/run_manuscript_analysis.R. Run `TINY_RNN_JLENS_ROOT="$PRIVATE" Rscript analysis/run_manuscript_analysis.R` from the original checkout. Outputs under manuscript may contain restricted data. Keep the two input versions separate. The public tables alone cannot regenerate this analysis or Figure 1.

## 中文

公开汇总表可独立重绘四个面板。原训练和绘图代码依照原作者授权获取。上面的校验命令只读核对版本，随后可预览训练计划。请另行取得原始事件映射、冻结配置和两版分析输入。原 R 程序覆盖图 2–5，不能用开发版替换冻结结果。所有个体数据和分析输出留在独立受控目录。

### Check input availability before running R

Run `python study/check_inputs.py "$PRIVATE/manuscript/frozen-results"`. It checks eleven named files and the plain or gzip records stream in the original preference order. A missing or empty file gives a nonzero exit. The check never substitutes a development result for a frozen result and never fits a model. Confirm the manifest, hashes and cohort permissions independently. A source snapshot or a manuscript attachment alone cannot supply these inputs.

运行前可用上述命令核对 12 个输入位置。该检查只验证文件存在、非空且可读，不代替来源、内容和许可核验。

## A002

Run `python -B run.py statistics` from the repository root. The [exporter](../../src/statistics_impl/cohort_tables.py) reads the [public synthetic cohort records](../../data/panels/figure3a_3b_a002_cohort_metrics.csv) and writes the following files in the new output directory under `a002/`. The numbers below refer to the historical analysis, not the article numbering.

| Output | Historical table | Selection |
| --- | --- | --- |
| dimension.csv | 2b | Selected dimension counts and row proportions by true dimension |
| rank.csv | 2c | Recovered rank counts and row proportions by true dimension |
| overlap.csv | 2d | Overlap and recovery flag for each synthetic replicate |
| components.csv | 3c, A002 only | Six diagnostics by dimension with 95% Wilson intervals |
| recovery.csv | 3d, A002 only | Joint recovery by dimension with 95% Wilson intervals |

Exact dimension and rank are separate diagnostics. Joint recovery allows an error of one in each and requires overlap of at least 0.8. Each group contains 20 replicates. The diagnostic plot pools all 60. No development cohorts, human losses or model-level sensitivity results are inferred. The original software and table files retain their source terms.

从现有公开合成队列独立生成五张表。归档表 2b、2c、2d 覆盖完整，3c、3d 只含 A002。每个真实维度有 20 个重复，合并图使用 60 个。未用确认性队列补造开发组，未重新发布上游文件。
