# Bloom Scores —— 十四套件乐谱工程源 · 千界花园


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-25 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/bloom-scores/commits/main) · **千界花园 · 研究线**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

承 / 衡 / 回 / 流 / 点 / 电 / 衍 / 辩 / 大河 / 山河四季 / 丝路行 / 协奏曲岳 / 编钟·华夏 / 节气八阕。

每套件收录：**MIDI 源**（.mid / score.midi）、**连续版总谱 PDF**、**制作报告 report.json**；承另含第二版 MusicXML 总谱。`电` 目前只有 MIDI 与制作报告，总谱 PDF 尚未产出。
**母带 FLAC（36–82 MB/件）不入库**（GitHub 体积限制），保留于本机归档 `桌面归档_2026-12-11/`；已发布至 Zenodo（音频存档，DOI 见下文）。

**定位**：创作工程源公开——乐谱、生成参数与制作报告可复现、可引用、可再编曲。许可：CC BY-NC 4.0（署名-非商业性使用）。

## 套件清单（实测）

小节数取自各套件 `report.json`（`bars` 或 `bars_per_movement` 求和）；PDF 为仓内实际文件。

| 套件 | 小节数 | 总谱 PDF | 备注 |
|---|---:|---|---|
| 承 | 1800 | 首版连续版 + 第二版总谱（2 份） | 另有第二版 MusicXML |
| 衡 | 580 | 1 份 | — |
| 回 | 750 | 1 份 | — |
| 流 | 600 | 1 份 | — |
| 点 | 490 | 1 份 | — |
| 电 | 600 | **无** | 仅 MIDI + report |
| 衍 | 820 | 1 份 | — |
| 辩 | 650 | 1 份 | — |
| 大河 | 620 | 1 份 | — |
| 山河四季 | 1640 | 1 份 | — |
| 丝路行 | 1500 | 1 份 | — |
| 协奏曲岳 | 620 | 2 份（`协奏曲岳_` / `岳_` 两版并存） | 待作者确认保留哪版 |
| 编钟·华夏 | 700 | 1 份 | — |
| 节气八阕 | 1440 | 1 份 | — |

**已知差异**：`电` 无总谱 PDF；`协奏曲岳` 仓库内同时存在两份内容不同的连续版总谱（非重复文件）；`承` 的第二版连续版 PDF 与首版连续版逐字节相同，已去重（保留首版连续版与第二版总谱）。

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | Bloom Scores | 十四套件乐谱工程源（MIDI+总谱PDF+制作报告；母带另存） |
| 所属体系 | 千界花园 · 研究线 |
| 主语言 | Python |
| 提交 / 最近推送 | 55 次提交 / 2026-12-14 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `MANIFEST.json` `NOTICE.md` `suites/` `tools/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

## 🔗 关联项目（千界花园）

| 项目 | 关系 |
|---|---|
| [score-universal-ir](https://github.com/YIMENGLAOSHI/score-universal-ir) | 通用乐谱 IR 编解码器（本库 MIDI/PDF 可作其测试语料） |
| [bloombloomgarden](https://github.com/YIMENGLAOSHI/bloombloomgarden) | 花园控制面 |
| [garden-index](https://github.com/YIMENGLAOSHI/garden-index) | 总目录 |

## 来源闭环（provenance）

本库套件由 [score-universal-ir](https://github.com/YIMENGLAOSHI/score-universal-ir) 的 `compositions/*.py` 生成（承/衡/回/点/电/衍/辩/节气…一一对应）；`report.json` 即该 IR 校验器的构建报告（form_spec / defect_codes / aesthetics）。母带渲染链：IR → MIDI → 母带（FLAC，本机另存）。
对应关系清单：score-universal-ir `corpus/bloom_scores_manifest.json`。

## 母带 Zenodo 存档（2026-12-12 已发布）

- **DOI**: [10.5281/zenodo.25124190](https://doi.org/10.5281/zenodo.25124190)（v2 当前版；concept 10.5281/zenodo.25119733 永不变）
- 内容：12 个完整母带 + 编钟·华夏/山河四季分卷（12MB×12）+ SHA256SUMS + RECONSTRUCT；共 **27 文件、1.02GB**（1,015,005,418 字节，2026-12-15 按 Zenodo API 实取）
- 许可：**CC BY-NC 4.0**（v2 起与仓库一致）；含战无不胜 v7.2（作者自选收录）
