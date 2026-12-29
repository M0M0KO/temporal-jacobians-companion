# 原工程命令

[README](../README.zh-CN.md)

先在仓库根目录运行 `python -B run.py prepare --out ../native`，然后进入 `../native`。下文旧命令中的根目录均指还原目录。需要外部输入或训练的命令不属于默认复算。

### 在浏览器中查看结果

[打开交互页面](https://m0m0ko.github.io/temporal-jacobians-companion/)，或下载[源码 ZIP](../DOWNLOADS.md) 后在本地浏览器打开 [index.html](../index.html)。

| 按钮 | 内容 |
| --- | --- |
| Recompute recovery summary | 读取已知系统的精确测量计数，对模型拟合队列独立重算五项标准下的恢复结果 |
| Check equivalence intervals | 逐项核验 24 个归档区间与等效界限，并列显示原分析判定 |
| Run example | 模拟二状态系统，比较预测和重新计算的有限变化，并检查仿射状态坐标变换下的不变性 |

90% 区间须完全落在每事件 ±0.005 纳特内。原判定还要求方案指定的参照可用，且双单侧检验（TOST）经 Holm 校正后的 p 值小于 0.05。24 项均未通过区间检验。网页读取原判定，未重跑参与者重采样或重算校正后的 p 值。见[原推断代码获取与校验方法](../docs/study/README.md#offline-access)。

### 环境与命令

需要 Python 3.10 或更高版本。在本版检出目录或解压后的根目录运行。[v0.1.0](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.0) 保留原发布版本，新增检查应在本版运行。

```bash
python build_browser.py
python -m pip install ".[fmri,plots]"
python -m unittest discover -s tests -v
python plot_panels.py panels.svg
temporal-jacobians demo --output demo-output
```

### 预期输出

示例生成模拟脑区时间序列，估计逐试次 beta，从已知二状态系统计算几何特征，并在 3 名留出模拟参与者上比较两个编码器。模拟信号被构造为与几何特征相关，用于演示分析流程。

| 输出 | 内容 |
| --- | --- |
| `predictors.csv` | 事件、参与者与预测变量 |
| `betas.npz` | 事件级 beta、事件 ID 和脑区 ID |
| `holdout.txt` | 留出模拟参与者 |
| `encoding.json` | 编码比较与参与者级结果 |

### 使用自己的任务 fMRI 数据

**安装完成后，请先切换到仓库外获准使用的受控目录，再执行下列命令。** 影像、参与者和事件 ID、预测变量、留出名单、逐人预测与评分以及全部运行输出均保留在该目录，勿放进公开仓库或公开问题帖。

准备已预处理的 4D BOLD NIfTI、同网格的 3D 整数标签图谱、BIDS `events.tsv` 和以秒计的 TR。先估计事件级脑区 beta，再比较基线编码器与增加雅可比特征的编码器。

```bash
temporal-jacobians bold --bold sub-01_preproc_bold.nii.gz --atlas atlas_in_bold_grid.nii.gz --events sub-01_events.tsv --tr 1.5 --run-id sub-01_task-flanker_run-1 --output run1.npz
temporal-jacobians compare --betas run1.npz run2.npz run3.npz run4.npz --predictors predictors.tsv --holdout holdout.txt --baseline task_indicator reaction_time --features g00 g01 g11 --alpha 100 --output comparison.json
```

第二条命令使用已准备的多个运行和预测变量表。完整字段、事件匹配、混杂回归量、体积剔除及 Python 接口见[任务 fMRI 使用说明（英文）](../docs/task-fmri.md)。

每位参与者跨次使用相同文本 ID，保留前导零。留出名单每行一人，不得重复、空行、带首尾空白或控制字符。开发组与留出组之间拒绝仅大小写或 Unicode 兼容形式不同的 ID。分析前仍需核对人员与标识的映射。

模型按事件 ID 精确对齐，在开发参与者上拟合，在独立留出参与者上评分。区间以参与者为统计单位。正则化参数、特征定义和状态协方差在读取留出结果前固定。预处理、空间配准、图谱覆盖和 QC 由数据分析流程负责。

### 重绘论文图表

绘图链接共用一张独立重绘，标签保留历史源表编号。对应关系见面板索引。

```bash
python study/verify_tables.py
python plot_panels.py panels.svg
```

