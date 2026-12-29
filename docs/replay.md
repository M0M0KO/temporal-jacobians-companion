# Temporal Jacobians

[English](../README.md) · [中文](../README.zh-CN.md) · [Panel guide](panel-guide.md) · [面板索引](panel-guide.zh-CN.md)

## Offline reproduction

Use Python 3.12 in a separate environment at the repository root. Choose a fresh output directory.

```bash
python -m pip install -r configs/requirements-replay.txt
python -B run.py verify
python -B run.py statistics
python -B run.py figures
```

[run.py](../run.py) prints the output directory. Use `python -B run.py reproduce --out outputs/check` for the combined check and `python -B run.py prepare` to restore the complete original checkout in a separate directory. See the [path guide](layout.md). The [manifest](../MANIFEST.csv) records byte counts and SHA-256 for tracked files except itself. Use the original bytes from the commit ZIP. Verification covers listed files. Each standalone analysis checks its own dependencies.

在仓库根目录使用独立环境。verify 校验清单，statistics 核查统计，figures 绘图，reproduce 合并执行，prepare 还原完整原生目录。输出目录须为新目录。单独复算与绘图不要求说明文件保持原样。

## Evidence

Recompute fitted recovery (3/60) and check exact-system counts (60/60) and six Wilson intervals. Check 24 archived intervals against ±0.005 without rerunning the bootstrap. The second SVG adds diagnostics for Figure 1C and distributions for S2B–D.

复算拟合系统恢复数 3/60，核对已知系统 60/60 及六个 Wilson 区间。检查 24 个已存区间是否落入 ±0.005，未重新抽样。第二张 SVG 补充图 1C 的诊断与 S2B–D 分布。

## Data reuse

The [source study](study/README.md) has separate terms. Its software licence was pending at the recorded revision. Three archived CSV files are included. The other ten tables and original analysis programs require an authorised source copy.

原研究版本的软件许可待核实。保留三张已有公开表，其余十张和原分析程序需通过获准的原工程获取。

## Version history

[v0.1.1](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.1) · [Downloads](../DOWNLOADS.md)

[Original v0.1.0](https://github.com/M0M0KO/temporal-jacobians-companion/releases/tag/v0.1.0)

The release numbers were consolidated. For earlier downloads, identify the exact commit and SHA-256 in the release notes.

版本号已整理。核对早期下载包时，请按发布说明中的提交号和 SHA-256 区分。
