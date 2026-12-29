# Temporal Jacobians｜时间雅可比

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat)](#快速上手)
[![Release](https://img.shields.io/badge/release-v0.1.1-286090?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1)
[![Code license](https://img.shields.io/badge/code-MIT-22863a?style=flat)](LICENSE)
[![Data license](https://img.shields.io/badge/data-source%20terms-007973?style=flat)](data/LICENSE.md)
[![Repository size](https://img.shields.io/github/repo-size/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion)
[![Stars](https://img.shields.io/github/stars/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/stargazers)
[![Forks](https://img.shields.io/github/forks/M0M0KO/temporal-jacobians-companion?style=flat)](https://github.com/M0M0KO/temporal-jacobians-companion/forks)

[English](README.md) · [主要发现](#主要发现) · [快速上手](#快速上手) · [图表与分析](#图表与分析) · [复现范围](#复现范围) · [数据获取](#数据获取)

**论文** · *From prediction to mechanism in psychoradiology: validation of recurrent neural networks using temporal Jacobians*

## 研究概述

循环模型能预测扰动后的响应，是否就意味着它还原了产生观测数据的机制？

我们把拟合后的模型与生成数据的系统逐一比较。模型通过了扰动响应检验，但在 **60 个模拟队列中，只有 3 个**满足全部机制恢复标准。

研究分别检验行为预测、拟合模型内部的干预响应和生成机制恢复。交互页面可用于复核结果，Python 工具可计算时间雅可比矩阵并拟合与事件对齐的任务 fMRI 编码模型。

## 主要发现

**怎样读图 1** · 先比较从已知系统和拟合模型中恢复机制的结果。人类行为分析另行检验不同架构给出的预测是否等效。

![怎样读图 1](figures/manuscript/Figure_1.png)

**源数据** · [机制恢复](data/panels/figure2a_recovery_rates.csv) · [模拟队列](data/panels/figure3a_3b_a002_cohort_metrics.csv) · [等效性](data/panels/figure4b_architecture_equivalence.csv)

| 研究问题 | 比较方法 | 主要发现与适用范围 |
| --- | --- | --- |
| 能从已知系统中恢复机制吗？ | 直接测量生成系统，并应用原恢复判据。 | 精确测量条件下，**60/60** 个模拟队列通过恢复检验。 |
| 预测扰动响应能说明什么？ | 分别检验拟合模型预测扰动响应和完整恢复生成机制的能力。 | 有限扰动 R² 和方向检验均通过，训练模型的完整生成机制恢复为 **3/60**。 |
| 对人类行为的预测是否等效？ | 在各模型共有的事件上，比较不同架构的集成预测。 | 在 **109 名参与者、73,219 个共同事件**上，**0/24** 组架构集成比较达到原等效标准。 |

[研究详情与补充结果](docs/analysis-guide.zh-CN.md)

## 快速上手

### 环境与命令

在仓库根目录使用独立的 Python 环境安装依赖，校验文件并复算公开统计结果。

```bash
python -m pip install -r configs/requirements-replay.txt
python -B run.py verify
python -B run.py statistics
```

### 预期输出

复算拟合恢复率和 6 个 Wilson 区间，核对 24 个已报告的等效性区间。统计和绘图命令会显示输出目录。

### 重绘论文图表

主图 1、2 和补图 S1、S2 链接原图。面板指南区分独立重绘与上游分析。

```bash
python -B run.py figures
```

运行 `python -B run.py reproduce` 可依次完成以上三步。原始工作流程见[命令指南](docs/native-commands.zh-CN.md)。

## 图表与分析

| 图号 | 分析 | 源数据 | 代码 |
| --- | --- | --- | --- |
| [图 1](figures/manuscript/Figure_1.png) | 干预保真与恢复 | [面板数据](docs/panel-guide.zh-CN.md#figure-1) | [绘图脚本](src/visualization/select_panels.py) |
| [图 2](figures/manuscript/Figure_2.png) | 预测充分性 | [面板数据](docs/panel-guide.zh-CN.md#figure-2) | [绘图脚本](src/visualization/select_panels.py) · [2A](scripts/plot_capacity.py) |
| [图 S1](figures/manuscript/Figure_S1.png) | 验证顺序 | [面板数据](docs/panel-guide.zh-CN.md#figure-s1) | [绘图脚本](src/visualization/overview.py) |
| [图 S2](figures/manuscript/Figure_S2.png) | 已知系统和学习系统 | [面板数据](docs/panel-guide.zh-CN.md#figure-s2) | [绘图脚本](src/visualization/select_panels.py) |

[代码来源和离线核验](docs/origins.md) · 运行 python -B scripts/plot_capacity.py --out relative.png 绘制图 2A 的相对损失。

## 复现范围

| 复现任务 | 已提供材料 | 额外条件 |
| --- | --- | --- |
| L1 · 重绘图表 | [面板表](data/panels) · [绘图代码](src/visualization) | 原 R 图版需补充输入 |
| L2 · 核对统计 | [比例与区间校验](docs/analysis-guide.zh-CN.md) | 重采样需要原记录 |
| L3 · 重跑实验 | [方法与输入要求](docs/study/README.md) | 获准程序和冻结输入 |

[详细方法、结果与局限](docs/analysis-guide.zh-CN.md)

[统计复算与输入要求](docs/replay.md)

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [run.py](run.py) | 校验、复算、绘图和还原原目录 |
| [configs](configs) | 配置、环境和路径对照 |
| [src](src) | 研究方法、统计与绘图实现 |
| [scripts](scripts) | 辅助工具与原生入口 |
| [data](data) | 已有公开输入与参考值 |
| [figures/manuscript](figures/manuscript) | 论文原图 |
| [figures](figures) | 已提供的图件或独立重绘预览 |
| [tests](tests) | 目录校验和原始测试 |
| [docs](docs) | 面板索引、方法与获取条件 |

[路径对照](configs/paths.csv) · [原命令运行说明](docs/layout.md)

## 数据获取

公开表与汇总字段来自[原始代码与数据仓库的固定提交 6233df2](docs/study/README.md#offline-access)。请按[原工程命令](docs/native-commands.zh-CN.md)重新生成交互页面。

[早期版本 · v0.1.0](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.0) · [最新发布版 · v0.1.1](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1) · [数据来源与条款](data/LICENSE.md) · [全部下载](DOWNLOADS.md)

## 引用

引用软件时，请按 [CITATION.cff](CITATION.cff) 注明作者（Jiatao Yan）和版本 [v0.1.1](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1)。如使用其他版本，请注明实际使用的[标签或提交号](docs/replay.md#version-history)。

首次发布 · 2026-11-26 UTC

## 许可

作者代码采用 [MIT 许可证](LICENSE)。数据和图表详见[使用条款](data/LICENSE.md)。第三方材料保留原许可。

## 联系与反馈

如有复现问题，请在 [Issue](https://github.com/M0M0KO/temporal-jacobians-companion/issues) 中注明软件版本、运行命令、相关图号或分析及实际输出。请勿附上个人数据或受限材料。
