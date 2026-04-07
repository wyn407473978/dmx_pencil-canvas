# Pencil JSON 格式参考 (.pen v2.9)

面向开发者的 Pencil 文档格式规范。

## 完整 Document 结构

```json
{
  "version": "2.9",
  "themes": {
    "mode": ["light", "dark"],
    "spacing": ["regular", "condensed"]
  },
  "variables": {
    "color.primary": { "type": "color", "value": "#007AFF" },
    "color.text": { "type": "color", "value": "#000000" },
    "spacing.base": { "type": "number", "value": 4 },
    "radius.card": { "type": "number", "value": 10 }
  },
  "children": [
    {
      "id": "page-frame",
      "type": "frame",
      "width": 390,
      "height": 844,
      "clip": true,
      "children": []
    }
  ]
}
```

## 变量类型

```typescript
// 布尔变量
"variables": {
  "flag.enabled": {
    "type": "boolean",
    "value": true
  }
}

// 颜色变量（支持主题覆盖）
"variables": {
  "color.surface": {
    "type": "color",
    "value": [
      { "value": "#FFFFFF", "theme": { "mode": "light" } },
      { "value": "#000000", "theme": { "mode": "dark" } }
    ]
  }
}

// 数字变量（支持主题覆盖）
"variables": {
  "text.heading": {
    "type": "number",
    "value": [
      { "value": 28, "theme": { "spacing": "regular" } },
      { "value": 24, "theme": { "spacing": "condensed" } }
    ]
  }
}
```

## 布局系统

Pencil 使用类 Flexbox 布局：

```json
{
  "id": "container",
  "type": "frame",
  "layout": "vertical",
  "gap": 16,
  "padding": [16, 16, 16, 16],
  "justifyContent": "start",
  "alignItems": "stretch",
  "children": [
    { "id": "header", "type": "frame", "width": "fill_container" },
    { "id": "content", "type": "frame", "width": "fill_container" },
    { "id": "footer", "type": "frame", "width": "fill_container" }
  ]
}
```

**布局属性：**
- `layout`: `"none"` | `"vertical"` | `"horizontal"`（默认 frame 是 horizontal，group 是 none）
- `gap`: 子元素间距
- `padding`: 内边距（单值或 [上右，下左] 或 [上，右，下，左]）
- `justifyContent`: `"start"` | `"center"` | `"end"` | `"space_between"` | `"space_around"`
- `alignItems`: `"start"` | `"center"` | `"end"`

**尺寸行为：**
- `"fit_content"`: 自适应内容
- `"fill_container"`: 填满父容器
- `"fit_content(100)"`: 有 fallback 的自适应

## 图形属性

### 填充（Fill）

```json
// 颜色（3位、6位、8位 RGBA）
"fill": "#007AFF"
"fill": "#ABC"
"fill": "#AABBCCDD"

// 颜色对象
"fill": {
  "type": "color",
  "enabled": true,
  "blendMode": "normal",
  "color": "#007AFF"
}

// 渐变
"fill": {
  "type": "gradient",
  "gradientType": "linear",
  "opacity": 1,
  "center": { "x": 0.5, "y": 0.5 },
  "size": { "width": 1, "height": 1 },
  "rotation": 90,
  "colors": [
    { "color": "#007AFF", "position": 0 },
    { "color": "#5856D6", "position": 1 }
  ]
}

// 图片
"fill": {
  "type": "image",
  "url": "./image.jpg",
  "mode": "fill"
}
```

### 描边（Stroke）

```json
"stroke": {
  "align": "center",
  "thickness": 1,
  "join": "round",
  "cap": "round",
  "dashPattern": [4, 4],
  "fill": "#E5E5EA"
}

// 异形描边
"stroke": {
  "thickness": {
    "top": 1,
    "right": 0,
    "bottom": 1,
    "left": 0
  },
  "fill": "#E5E5EA"
}
```

### 效果（Effects）

```json
// 阴影
"effect": {
  "type": "shadow",
  "shadowType": "outer",
  "offset": { "x": 0, "y": 2 },
  "spread": 4,
  "blur": 8,
  "color": "#00000020"
}

// 模糊
"effect": {
  "type": "blur",
  "radius": 10
}

// 背景模糊
"effect": {
  "type": "background_blur",
  "radius": 20
}
```

## 对象类型详解

### Frame（框架容器）

```json
{
  "id": "main-frame",
  "type": "frame",
  "x": 0,
  "y": 0,
  "width": 390,
  "height": 844,
  "clip": false,
  "layout": "vertical",
  "gap": 8,
  "padding": 16,
  "cornerRadius": 0,
  "fill": "#F2F2F7",
  "stroke": {
    "thickness": 0,
    "fill": "transparent"
  },
  "children": []
}
```

### Rectangle（矩形）

```json
{
  "id": "card",
  "type": "rectangle",
  "x": 16,
  "y": 155,
  "width": 358,
  "height": 80,
  "cornerRadius": 10,
  "fill": "#FFFFFF",
  "stroke": {
    "thickness": 0.5,
    "fill": "#E5E5E5"
  },
  "effect": {
    "type": "shadow",
    "shadowType": "outer",
    "offset": { "x": 0, "y": 2 },
    "spread": 0,
    "blur": 4,
    "color": "#00000010"
  }
}
```

### Text（文本）

```json
{
  "id": "title",
  "type": "text",
  "x": 32,
  "y": 167,
  "width": 300,
  "textGrowth": "fixed-width",
  "content": "React学习笔记",
  "fontFamily": "SF Pro",
  "fontSize": 16,
  "fontWeight": "600",
  "textAlign": "left",
  "textAlignVertical": "top",
  "fill": "#000000"
}
```

### Group（分组）

```json
{
  "id": "card-group",
  "type": "group",
  "layout": "vertical",
  "gap": 12,
  "children": [
    { "id": "card-1", "type": "rectangle" },
    { "id": "card-2", "type": "rectangle" }
  ]
}
```

### Icon Font（图标）

```json
{
  "id": "icon-add",
  "type": "icon_font",
  "x": 330,
  "y": 762,
  "width": 24,
  "height": 24,
  "iconFontFamily": "lucide",
  "icon": "plus",
  "fill": "#FFFFFF"
}
```

## 组件和实例系统

### 定义组件

```json
{
  "id": "note-card",
  "type": "frame",
  "reusable": true,
  "width": 358,
  "height": 80,
  "layout": "vertical",
  "padding": 12,
  "cornerRadius": 10,
  "fill": "#FFFFFF",
  "stroke": {
    "thickness": 0.5,
    "fill": "#E5E5E5"
  },
  "children": [
    {
      "id": "card-title",
      "type": "text",
      "textGrowth": "fixed-width",
      "content": "标题",
      "fontSize": 16,
      "fontWeight": "600",
      "fill": "#000000"
    },
    {
      "id": "card-desc",
      "type": "text",
      "textGrowth": "fixed-width",
      "content": "描述文本",
      "fontSize": 14,
      "fill": "#8E8E93"
    }
  ]
}
```

### 使用组件实例

```json
{
  "id": "note-card-1",
  "type": "ref",
  "ref": "note-card",
  "x": 16,
  "y": 155
}
```

### 覆盖实例属性

```json
{
  "id": "note-card-2",
  "type": "ref",
  "ref": "note-card",
  "x": 16,
  "y": 243,
  "descendants": {
    "card-title": {
      "content": "TypeScript 最佳实践"
    },
    "card-desc": {
      "content": "TypeScript 是 JavaScript 的超集..."
    }
  }
}
```

### 嵌套实例的子实例自定义

```json
{
  "id": "red-button",
  "type": "ref",
  "ref": "button",
  "fill": "#FF3B30",
  "descendants": {
    "label": {
      "text": "Delete",
      "fill": "#FFFFFF"
    }
  }
}
```

## 插槽（Slot）

标记容器内的占位区域，用于可替换内容：

```json
{
  "id": "panel",
  "type": "frame",
  "reusable": true,
  "slot": ["card", "list-item"],
  "children": [
    {
      "id": "panel-header",
      "type": "frame",
      "fill": "#FF0000"
    },
    {
      "id": "panel-content",
      "type": "frame",
      "fill": "#00FF00"
    }
  ]
}
```

## 主题系统

```json
{
  "themes": {
    "mode": ["light", "dark"],
    "spacing": ["regular", "condensed"]
  },
  "variables": {
    "color.background": {
      "type": "color",
      "value": [
        { "value": "#FFFFFF", "theme": { "mode": "light" } },
        { "value": "#000000", "theme": { "mode": "dark" } }
      ]
    }
  },
  "children": [
    {
      "id": "page-light",
      "type": "frame",
      "theme": { "mode": "light" },
      "fill": "$color.background"
    },
    {
      "id": "page-dark",
      "type": "frame",
      "theme": { "mode": "dark" },
      "fill": "$color.background"
    }
  ]
}
```

## 从 UI Spec 生成 .pen 的映射规则

| UI Spec 概念 | Pencil 属性 |
|--------------|-------------|
| 页面尺寸 | `frame.width`, `frame.height` |
| 背景色 | `frame.fill` |
| 组件卡片 | `rectangle` + `cornerRadius` |
| 组件间距 | `layout: vertical/horizontal` + `gap` |
| 内边距 | `padding` |
| 文字样式 | `text.fontFamily`, `fontSize`, `fontWeight` |
| 图标 | `icon_font.iconFontFamily`, `icon` |
| 阴影 | `effect.type: shadow` |
| 可复用组件 | `reusable: true` |
| 组件实例 | `type: ref`, `ref: 组件id` |

## 生成函数模板

```javascript
function generatePenFile(uiSpec) {
  return {
    version: "2.9",
    themes: {
      mode: ["light", "dark"]
    },
    variables: {
      "color.primary": { type: "color", value: uiSpec.theme.primary },
      "color.background": { type: "color", value: uiSpec.theme.background },
      "spacing.base": { type: "number", value: uiSpec.spacing.base }
    },
    children: uiSpec.pages.map(page => generateFrame(page))
  };
}

function generateFrame(page) {
  return {
    id: page.id,
    type: "frame",
    width: page.width,
    height: page.height,
    clip: true,
    fill: page.backgroundColor,
    children: page.components.map(comp => generateComponent(comp))
  };
}
```
