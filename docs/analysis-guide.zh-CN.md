# 研究详情与补充结果

[README](../README.zh-CN.md) · [面板数据](panel-guide.zh-CN.md) · [运行命令](native-commands.zh-CN.md)

主图 1、2 和补图 S1、S2 链接原图。面板指南区分独立重绘与上游分析。

[训练与 R 绘图 · 源码核验及输入](../docs/study/README.md)

人类证据来自行为记录。[交互页面](https://m0m0ko.github.io/temporal-jacobians-companion/)读取[归档汇总结果](../data/aggregates/analysis_summary.json)。任务 fMRI 示例使用模拟数据。

## 分析细节

[页面构建程序](../scripts/build_browser.py)仅依赖 Python 标准库。它分别核对各条件、维度、计数和 95% Wilson 区间，逐个检查重复实验编号，并比对模型恢复结果与归档汇总。全部成功后才替换旧页。可打开 `index.html?selftest`，在浏览器控制台查看 `document.documentElement.dataset.selftest` 是否为 `pass`。

[plot_panels.py](../src/visualization/plot_panels.py) 将下列四个面板从同一组通过核验的表独立重绘为一份可编辑 SVG。每次运行请选择新文件名，3b 使用确定性的横向偏移。原排版见[原 R 分析程序的获取说明](../docs/study/README.md#offline-access)，完整图件还需要额外冻结输入。合成恢复队列属于研究基准，二状态系统及影像示例仅演示软件。

| 图表或分析 | 怎样比较 | 代码与依据 |
| --- | --- | --- |
| 图 S2A | 核对恢复率 | [index.html](../index.html) · [figure2a_recovery_rates.csv](../data/panels/figure2a_recovery_rates.csv) |
| 图 1A–B | 逐队列比较重叠度、有限扰动预测误差和方向准确率 | [analysis_summary.json](../data/aggregates/analysis_summary.json) · [figure3a_3b_a002_cohort_metrics.csv](../data/panels/figure3a_3b_a002_cohort_metrics.csv) |
| 图 2B | 核对跨架构行为预测的等效性 | [index.html](../index.html) · [figure4b_architecture_equivalence.csv](../data/panels/figure4b_architecture_equivalence.csv) |

重绘预览涵盖 1A–B、2B 和 S2A。[诊断图](../figures/previews/diagnostics.svg)覆盖 1C 和 S2B–D。S1 的预览为独立示意图。2A 可重绘相对损失，绝对值需要原始汇总表。

## 依据与限制

| 分析 | 仓库提供 | 另需输入 |
| --- | --- | --- |
| 归档汇总结果复核 | 冻结源表、判定规则和交互页面 | 完整模型拟合与参与者重采样使用原分析输入 |
| 二状态与任务 fMRI 演示 | 生成数据和可运行示例 | 无需人体影像 |
| 自有任务 fMRI 编码分析 | 事件估计、雅可比特征和参与者留出比较接口 | 经 QC 的影像、图谱、事件、预测变量及预先固定的划分 |

[研究方法](../docs/task-fmri.md) · [复现说明](../README.zh-CN.md#快速上手) · [数据来源](../README.zh-CN.md#数据获取) · [下载](../DOWNLOADS.md)

## 来源、引用与许可

[衍生数据与第三方材料的适用条款](../data/LICENSE.md)

代码与软件文档采用 [MIT 许可证](../LICENSE)。[source-data](../data) 中的归档结果及嵌入 [index.html](../index.html) 的副本遵循原始来源条款。

引用研究时，请使用[首页](../README.zh-CN.md)的英文论文题目。

表中图号以论文图号 为准。源文件名保留旧编号（2a → S2A，3a–b → 1A–B，4b → 2B）。

[代码来源与面板 2A](origins.md)
