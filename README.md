# Bloom Scores —— 十四套件乐谱工程源 · 千界花园

承 / 衡 / 回 / 流 / 点 / 电 / 衍 / 辩 / 大河 / 山河四季 / 丝路行 / 协奏曲岳 / 编钟·华夏 / 节气八阕。

每套件收录：**MIDI 源**（.mid / score.midi）、**连续版总谱 PDF**、**制作报告 report.json**；承另含第二版 MusicXML 总谱。
**母带 FLAC（36–82 MB/件）不入库**（GitHub 体积限制），保留于本机归档 `桌面归档_2026-12-11/`；如公开发布将走 Zenodo（音频存档）。

**定位**：创作工程源公开——乐谱、生成参数与制作报告可复现、可引用、可再编曲。许可：CC BY-NC 4.0（署名-非商业性使用）。

## 🔗 关联项目（千界花园）

| 项目 | 关系 |
|---|---|
| [score-universal-ir](https://github.com/yimeng2026/score-universal-ir) | 通用乐谱 IR 编解码器（本库 MIDI/PDF 可作其测试语料） |
| [bloombloomgarden](https://github.com/yimeng2026/bloombloomgarden) | 花园控制面 |
| [garden-index](https://github.com/yimeng2026/garden-index) | 总目录 |

## 来源闭环（provenance）

本库套件由 [score-universal-ir](https://github.com/yimeng2026/score-universal-ir) 的 `compositions/*.py` 生成（承/衡/回/点/电/衍/辩/节气…一一对应）；`report.json` 即该 IR 校验器的构建报告（form_spec / defect_codes / aesthetics）。母带渲染链：IR → MIDI → 母带（FLAC，本机另存）。
对应关系清单：score-universal-ir `corpus/bloom_scores_manifest.json`。

## 母带 Zenodo 存档（2026-12-12 已发布）

- **DOI**: [10.5281/zenodo.25124190](https://doi.org/10.5281/zenodo.25124190)（v2 当前版；concept 10.5281/zenodo.25119733 永不变）
- 内容：12 个完整母带 + 编钟·华夏/山河四季分卷（12MB×12）+ SHA256SUMS + RECONSTRUCT；共 28 文件 1.05GB
- 许可：**CC BY-NC 4.0**（v2 起与仓库一致）；27 文件 1.02GB；含战无不胜v7.2（作者自选收录）
