# 主题与行业风格

## consulting

- `theme_id`: consulting
- `gpt_image_style`: data-science-consulting
- 版式偏好：dashboard, pipeline, hub-spoke
- 气质：McKinsey / BCG 咨询信息图

## medical

- `theme_id`: medical
- `gpt_image_style`: geometric-clinical-case
- 版式偏好：hub-spoke, layer-architecture, dashboard
- 气质：冷静、专业、医疗蓝绿

## government

- `theme_id`: government
- `gpt_image_style`: swiss-grid
- 版式偏好：pyramid, pipeline, organization-chart
- 气质：庄重、网格、低饱和

## research

- `theme_id`: research
- `gpt_image_style`: geometric-duotone-thesis
- 版式偏好：timeline, tree, dashboard
- 气质：学术、双色几何

## theme worker 输出

写入 `stages/00_theme.json`：

```json
{
  "theme_id": "medical",
  "gpt_image_style": "geometric-clinical-case",
  "color_tokens": {},
  "icon_set": "corporate-outline",
  "layout_preferences": ["hub-spoke", "layer-architecture"]
}
```

用户未指定时，从材料关键词推断；医疗场景优先 medical。
