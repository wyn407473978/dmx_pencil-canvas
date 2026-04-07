---
name: pencil-canvas
description: Pencil .pen 文件生成器 - 将 UI 设计转换为 Pencil JSON 格式的 .pen 文件。用于 (1) 根据 UI Spec JSON 生成可编辑的 .pen 线框图文件，(2) 生成组件和实例，(3) 支持变量和主题系统。当用户要求生成 .pen 文件、将 UI 设计导出为 Pencil 格式、或需要生成可交互的线框图时使用。
---

# Pencil Canvas - .pen 文件生成器

将 UI 设计规范转换为 Pencil JSON 格式（`.pen` 文件）。

## 核心能力

1. **UI Spec → .pen 转换** - 读取 UI Spec JSON，生成完整的 `.pen` 文件
2. **组件系统** - 生成可重用的组件（`reusable: true`）和实例（`type: "ref"`）
3. **变量和主题** - 支持文档级变量和主题切换
4. **Flexbox 布局** - 支持 `layout`、`gap`、`justifyContent`、`alignItems` 等布局属性

## .pen 文件格式

```json
{
  "version": "2.9",
  "themes": {
    "mode": ["light", "dark"],
    "spacing": ["regular", "condensed"]
  },
  "variables": {
    "color.primary": { "type": "color", "value": "#007AFF" },
    "color.background": { "type": "color", "value": "#FFFFFF" },
    "spacing.base": { "type": "number", "value": 4 }
  },
  "children": [
    { /* Frame、Rectangle、Text、Group 等 */ }
  ]
}
```

## 支持的对象类型

| 类型 | 说明 | 关键属性 |
|------|------|----------|
| `frame` | 容器框架 | `width`, `height`, `layout`, `clip`, `children` |
| `rectangle` | 矩形 | `width`, `height`, `cornerRadius`, `fill`, `stroke` |
| `text` | 文本 | `content`, `fontSize`, `fontWeight`, `textAlign` |
| `ellipse` | 椭圆 | `width`, `height`, `innerRadius` |
| `line` | 线条 | `width`, `height`, `stroke` |
| `group` | 分组 | `layout`, `children` |
| `icon_font` | 图标 | `iconFontFamily`, `icon` |
| `ref` | 实例引用 | `ref`（组件ID）, `descendants`（覆盖属性） |

## 填充（Fill）类型

```json
// 单色填充
"fill": "#007AFF"

// 渐变填充
"fill": {
  "type": "gradient",
  "gradientType": "linear",
  "rotation": 90,
  "colors": [
    { "color": "#007AFF", "position": 0 },
    { "color": "#5856D6", "position": 1 }
  ]
}

// 描边
"stroke": {
  "align": "center",
  "thickness": 1,
  "fill": "#E5E5EA"
}
```

## 使用方法

### 1. UI Spec 转换为 .pen

提供 UI Spec JSON，生成对应的 `.pen` 文件：

```json
{
  "pages": {
    "NotesListPage": {
      "width": 390,
      "height": 844,
      "backgroundColor": "#F2F2F7",
      "components": {
        "NavigationBar": { "y": 47, "height": 44 },
        "SearchBar": { "y": 103, "height": 36 },
        "NoteCard": { "height": 80 }
      }
    }
  }
}
```

### 2. 生成 .pen 文件

将 UI Spec JSON 作为输入，输出 `.pen` JSON 文件。

## 输出规范

每个 `.pen` 文件必须：
1. 声明 `version: "2.9"`
2. 顶层对象使用 Frame 或 Group
3. 所有对象必须有唯一 `id`（不含 `/`）
4. 位置使用 `x`, `y`（相对于父容器）
5. 尺寸使用 `width`, `height`

## 文件命名

- 页面文件：`{PageName}.pen`（如 `NotesListPage.pen`）
- 组件库：`components.pen`
- 完整项目：`{ProjectName}.pen`
