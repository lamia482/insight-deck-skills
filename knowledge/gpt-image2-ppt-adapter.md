# gpt-image2-ppt Adapter

insight-deck 内部用语义页类型；导出给 gpt-image2-ppt 时必须映射为 `cover | content | data`。

## page_type 映射

| insight-deck `semantic_type` | gpt-image2-ppt `page_type` |
|------------------------------|----------------------------|
| cover | cover |
| overview | content |
| module | content |
| summary | content |
| qa | content |
| data-heavy（单页 KPI ≥4） | data |

## slides_plan.md 生成（source of truth）

1. Frontmatter：`title` 来自 `06_deck_plan.json`
2. 每页一个 `##` 标题：`## N. [page_type] 标题行`
3. 正文：压缩后的要点（遵守 compression-rules.md）
4. 可选：在 `[content]` 后加 `layout=hub-spoke` 等 hint（仅备注，gpt 不强制解析）

## slide_spec 最低字段

visual worker 为每页写 `pages/page_NNN/page_spec.json`：

```json
{
  "layout": "hub-spoke infographic, 16:9",
  "elements": {
    "title": {"type": "text", "content": "..."},
    "subtitle": {"type": "text", "content": "..."},
    "card_1": {"type": "card", "heading": "...", "body": "..."}
  }
}
```

`md_to_slides_plan.py` 将 `slide_spec` 合并进 `slides_plan.json` 每页。

## Handoff checklist（Mode C）

1. `07_review.json` 的 `status` 为 `pass`
2. 已生成 `slides_plan.md`
3. 运行 `python3 scripts/md_to_slides_plan.py runs/<id>/slides_plan.md -o runs/<id>/slides_plan.json`
4. 读取 gpt-image2-ppt skill
5. 封面冒烟：`generate_ppt.py --plan slides_plan.json --style styles/<gpt_image_style>.md --slides 1`
6. **用户确认封面**
7. 全量：`generate_ppt.py --plan ... --style ...`（无 `--slides` 限制）
8. 复制产物到 `runs/<id>/final/`

## gpt-image2-ppt 路径

默认相对 insight/skills：

```
../gpt-image2-ppt-skills/scripts/generate_ppt.py
```

或通过环境变量 `GPT_IMAGE2_PPT_ROOT`。
