# 图表与分析

[README](../README.zh-CN.md)

主图 1、2 和补图 S1、S2 链接原图。独立 Python 重绘使用[三张公开表](../data/panels)。[归档核对](origins.md)统一换行后核实了 13 份源码和 13 张表。原始 R 绘图、拟合和重采样还需另获授权的原工程及 A002、A003 开发阶段的冻结输入。后续 fMRI 工程无法确定主实验的实际执行版本。


<a id="figure-1"></a>

## 图 1

[图 1](../figures/manuscript/Figure_1.png) · [重绘预览](../figures/previews/Figure_1.svg) · [绘图脚本](../src/visualization/select_panels.py)

**干预保真与恢复**

| 面板 | 指标与筛选 | 输入 | 绘图或核验入口 |
| --- | --- | --- | --- |
| 1A | 重叠与预测误差 · A002 overlap × clipped 1 − R² | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| 1B | 各真实维度符号准确率 · A002 finite_sign_accuracy by true dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| 1C | 维度和秩精确匹配、重叠与综合恢复 · Exact dimension and rank, overlap ≥ 0.8, complete recovery ±1 | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |

<a id="figure-2"></a>

## 图 2

[图 2](../figures/manuscript/Figure_2.png) · [重绘预览](../figures/previews/Figure_2.svg) · [绘图脚本](../src/visualization/select_panels.py)

**预测充分性**

draw() · 归档 4b 显示全部 24 项，其中最接近的 6 项为子集。A 的损失曲线见下方独立脚本。

[figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv)

[plot_panels.py](../src/visualization/plot_panels.py)

| 面板 | 指标与筛选 | 输入 | 绘图或核验入口 |
| --- | --- | --- | --- |
| 2A | 24 项相对 GRU-64 的损失。绝对值需要原容量表和参考均值表 | [CSV](../data/panels/figure4b_architecture_equivalence.csv) | [plot_capacity.py](../scripts/plot_capacity.py) |
| 2B | 全部 24 项区间，原图为最近六项 · All 24 intervals vs ±0.005, expanded view of the six closest | [figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv) | [draw()](../src/visualization/plot_panels.py#L17) |

<a id="figure-s1"></a>

## 图 S1

[图 S1](../figures/manuscript/Figure_S1.png) · [绘图脚本](../src/visualization/overview.py)

**验证顺序**

[独立示意图](../figures/previews/overview.svg)概括原图流程。

[README.md](study/README.md)

| 面板 | 指标与筛选 | 输入 | 绘图或核验入口 |
| --- | --- | --- | --- |
| S1 | 仅流程说明 · Workflow only | — | [overview.py](../src/visualization/overview.py) |

<a id="figure-s2"></a>

## 图 S2

[图 S2](../figures/manuscript/Figure_S2.png) · [重绘预览](../figures/previews/Figure_S2.svg) · [绘图脚本](../src/visualization/select_panels.py)

**已知系统和学习系统**

| 面板 | 指标与筛选 | 输入 | 绘图或核验入口 |
| --- | --- | --- | --- |
| S2A | 按维度核算恢复率 · Exact and fitted counts by dimension, Wilson 95% | [figure2a_recovery_rates.csv](../data/panels/figure2a_recovery_rates.csv) · [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_panels.py#L17) |
| S2B | 重叠分布 · A002 output_influence_overlap | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |
| S2C | 入选维度 · A002 selected_minimal_dimension × true_dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |
| S2D | 恢复秩 · A002 recovered_j_rank × true_dimension | [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) | [draw()](../src/visualization/plot_diagnostics.py#L7) |

[代码来源与面板 2A](origins.md)
