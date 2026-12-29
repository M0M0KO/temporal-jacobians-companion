# Source provenance / 源码与图件来源

The [source manifest](../configs/study/source.json) pins the historical author implementation. An offline archive at that revision matched all 13 listed source files and [13 CSV digests](../configs/study/tables.json) after newline normalization. The historical URL returned 404 during the check. Redistribution permission for the upstream package remains unresolved. This repository includes three public panel tables and independent companion code.

## Distinguishing the follow-up code

A separate fMRI validation snapshot matches 11 Python files in the pinned source manifest, including training, inference and reporting. The later neural analyses have their own provenance. These matches do not establish the execution version of the primary study. The [input checker](../scripts/study/check_inputs.py) lists the required A002 and A003-development files. Keep participant-indexed records in controlled storage.

## Original workflow

Prepare an isolated tree from this checkout. Replace the example paths with authorized locations.

    python -B run.py prepare --out ../native
    cd ../native
    python study/check.py /secure/original
    python study/verify_tables.py /secure/original
    python study/check_inputs.py /secure/original/manuscript/frozen-results

The final command checks readability only. The frozen inputs were unavailable. See the [historical workflow](study/README.md) for the original R and Python commands. Training, resampling and full R rendering remain unverified.

## Statistical archive check

From the companion checkout, with an authorized copy of the original revision, run

    python -B scripts/check_statistics.py /secure/original

The [independent checker](../scripts/check_statistics.py) verifies the normalized hashes of [three statistical records](../configs/study/statistics.json) before comparing the original summary, validation log and statistical table to the public panel data. The six recovery rows agree. Exact recovery was 60/60 and learned recovery 3/60. The separate development diagnostic was 0/9 and excluded from confirmatory evidence.

None of 24 model intervals fell wholly inside the equivalence margin. The original statistical table gives the best model interval only. The check compares that interval, the 109-participant denominator, 73,219 common events and 9,440 J-lens records where corresponding summaries exist. The event and record totals are reported counts. Recounting observations and rerunning inference require the controlled inputs.

## Independent Figure 2A analysis

Run either command from the companion checkout with Matplotlib installed. Use a new output path.

    python -B scripts/plot_capacity.py --out relative.png
    python -B scripts/plot_capacity.py --original /secure/original --out /secure/absolute.png

The [script](../scripts/plot_capacity.py) draws 24 losses relative to GRU-64 from [Figure 2B contrasts](../data/panels/figure4b_architecture_equivalence.csv). Absolute values require the original capacity and reference mean tables. The script checks their digests and compares every model difference against the public contrasts within 1e-10 nats/event. This checks summary consistency only.

Figures 1, 2, S1 and S2 preserve original artwork. The [workflow preview](../figures/previews/overview.svg) is an independent diagram. See the [panel guide](panel-guide.md) for redraw coverage.

## 中文说明

原工程离线副本的 13 份源码和 13 张表与清单一致。原工程再分发许可待确认，未加入上游源码及其余十张表。主图和补图均保留原图。新增图 2A 脚本为独立实现，公开数据可画相对损失，授权原表可画绝对损失。24 个差值均已核对。后续 fMRI 验证快照有 11 份 Python 文件与原版本一致，主实验执行版本和冻结输入仍待核实，完整训练、重采样和原 R 流程尚未复跑。新增统计核对脚本验证三份统计归档，比较六行恢复率、24 项等效性判断和最佳模型区间。事件数与记录数仅核对已有汇总。
