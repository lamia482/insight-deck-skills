# insight-deck-skills

将会议纪要、Word/PDF/Markdown 等材料自动抽取为结构化信息图 deck，默认产出完整 `.pptx`（Mode C），并与 [gpt-image2-ppt-skills](https://github.com/lamia482/gpt-image2-ppt-skills) 串联出图。

## 能力概览

| 组件 | 职责 |
|------|------|
| **insight-deck**（主 skill） | Orchestrator：9 步 pipeline、双闸门、增量优化 |
| **workers/** | 内部 worker，不单独安装 |
| **gpt-image2-ppt** | 按 `slides_plan.json` 出图并打包 pptx |

## 安装

```bash
git clone https://github.com/lamia482/insight-deck-skills.git
cd insight-deck-skills
bash install_as_skill.sh
```

或手动 symlink（对齐 `~/.agents/skills/` 生态）：

```bash
ln -sfn "$(pwd)/insight-deck" ~/.agents/skills/insight-deck
```

## 使用

在 Cursor / Codex 中说：

> 用 insight-deck 把这份会议记录做成信息图 PPT

默认 **Mode C（full_deck）**：结构确认 → 封面确认 → 全量出图。

可选降级：

- `--mode structure_only`：只要 JSON + Mermaid，不出图
- `--mode prompt_pack`：只要 image prompts，不调 gpt-image2-ppt

## 目录结构

```
insight-deck-skills/
├── insight-deck/SKILL.md      # 主入口
├── workers/                   # 9 个内部 worker
├── knowledge/                 # 版式、配色、adapter 规范
├── schemas/                   # JSON Schema
├── templates/                 # 版式骨架
├── examples/                  # 金标准样例
└── scripts/                   # Phase 2 自动化脚本
```

## 与 gpt-image2-ppt 的关系

insight-deck 负责「理解 + 规划」；gpt-image2-ppt 负责「出图 + 打包」。handoff 前会生成标准 `slides_plan.md`，经 `scripts/md_to_slides_plan.py` 转为 `slides_plan.json`。

## 许可证

MIT
