#!/usr/bin/env python3
"""
Pencil .pen 文件生成器
将 UI Spec JSON 转换为 Pencil JSON 格式的 .pen 文件
"""

import json
import sys
import argparse
from pathlib import Path
from typing import Any

def hex_to_pencil_color(hex_color: str) -> str:
    """转换颜色格式为 Pencil 接受的格式"""
    if not hex_color:
        return "#000000"
    hex_color = hex_color.strip()
    if not hex_color.startswith("#"):
        hex_color = "#" + hex_color
    # 3位转6位
    if len(hex_color) == 4:
        hex_color = "#" + hex_color[1] * 2 + hex_color[2] * 2 + hex_color[3] * 2
    return hex_color.upper()

def generate_rectangle(comp: dict, defaults: dict) -> dict:
    """生成矩形对象"""
    rect = {
        "id": comp.get("id", f"rect-{id(comp)}"),
        "type": "rectangle",
        "x": comp.get("x", 0),
        "y": comp.get("y", 0),
        "width": comp.get("width", 100),
        "height": comp.get("height", 40),
    }
    
    if "backgroundColor" in comp:
        rect["fill"] = hex_to_pencil_color(comp["backgroundColor"])
    elif "background" in comp:
        rect["fill"] = hex_to_pencil_color(comp["background"])
    
    if "borderRadius" in comp:
        rect["cornerRadius"] = comp["borderRadius"]
    
    if "border" in comp:
        border = comp["border"]
        if isinstance(border, dict):
            rect["stroke"] = {
                "thickness": border.get("width", 1),
                "fill": hex_to_pencil_color(border.get("color", "#E5E5E5"))
            }
        else:
            rect["stroke"] = {"thickness": 1, "fill": "#E5E5E5"}
    
    if "shadow" in comp:
        shadow = comp["shadow"]
        rect["effect"] = {
            "type": "shadow",
            "shadowType": "outer",
            "offset": {"x": shadow.get("x", 0), "y": shadow.get("y", 2)},
            "spread": shadow.get("spread", 0),
            "blur": shadow.get("blur", 4),
            "color": hex_to_pencil_color(shadow.get("color", "#00000010"))
        }
    
    return rect

def generate_text(comp: dict, defaults: dict) -> dict:
    """生成文本对象"""
    text = {
        "id": comp.get("id", f"text-{id(comp)}"),
        "type": "text",
        "x": comp.get("x", 0),
        "y": comp.get("y", 0),
        "width": comp.get("width", 200),
        "textGrowth": "fixed-width",
    }
    
    if "content" in comp:
        text["content"] = comp["content"]
    
    if "fontSize" in comp:
        text["fontSize"] = comp["fontSize"]
    if "fontWeight" in comp:
        text["fontWeight"] = str(comp["fontWeight"])
    if "color" in comp:
        text["fill"] = hex_to_pencil_color(comp["color"])
    elif "textColor" in comp:
        text["fill"] = hex_to_pencil_color(comp["textColor"])
    if "textAlign" in comp:
        text["textAlign"] = comp["textAlign"]
    
    return text

def generate_icon(comp: dict, defaults: dict) -> dict:
    """生成图标对象"""
    icon = {
        "id": comp.get("id", f"icon-{id(comp)}"),
        "type": "icon_font",
        "x": comp.get("x", 0),
        "y": comp.get("y", 0),
        "width": comp.get("width", 24),
        "height": comp.get("height", 24),
    }
    
    if "iconFamily" in comp:
        icon["iconFontFamily"] = comp["iconFamily"]
    elif "iconFontFamily" in comp:
        icon["iconFontFamily"] = comp["iconFontFamily"]
    else:
        icon["iconFontFamily"] = "lucide"
    
    if "icon" in comp:
        icon["icon"] = comp["icon"]
    
    if "color" in comp:
        icon["fill"] = hex_to_pencil_color(comp["color"])
    
    return icon

def generate_frame(page: dict, defaults: dict) -> dict:
    """生成 Frame（页面或容器）"""
    frame = {
        "id": page.get("id", page.get("name", "frame")),
        "type": "frame",
        "x": page.get("x", 0),
        "y": page.get("y", 0),
        "width": page.get("width", 390),
        "height": page.get("height", 844),
        "clip": page.get("clip", True),
    }
    
    # 布局
    if "layout" in page:
        frame["layout"] = page["layout"]
    if "gap" in page:
        frame["gap"] = page["gap"]
    if "padding" in page:
        frame["padding"] = page["padding"]
    
    # 背景色
    if "backgroundColor" in page:
        frame["fill"] = hex_to_pencil_color(page["backgroundColor"])
    
    # 子元素
    children = []
    for comp in page.get("children", []):
        comp_type = comp.get("type", "rectangle")
        if comp_type == "rectangle" or comp_type == "view" or comp_type == "card":
            children.append(generate_rectangle(comp, defaults))
        elif comp_type == "text" or comp_type == "label":
            children.append(generate_text(comp, defaults))
        elif comp_type == "icon" or comp_type == "icon_font":
            children.append(generate_icon(comp, defaults))
        elif comp_type == "frame":
            children.append(generate_frame(comp, defaults))
        elif comp_type == "group":
            children.append(generate_group(comp, defaults))
        else:
            # 默认当矩形处理
            children.append(generate_rectangle(comp, defaults))
    
    if children:
        frame["children"] = children
    
    return frame

def generate_group(comp: dict, defaults: dict) -> dict:
    """生成 Group（分组）"""
    group = {
        "id": comp.get("id", f"group-{id(comp)}"),
        "type": "group",
    }
    
    if "layout" in comp:
        group["layout"] = comp["layout"]
    if "gap" in comp:
        group["gap"] = comp["gap"]
    if "padding" in comp:
        group["padding"] = comp["padding"]
    
    children = []
    for child in comp.get("children", []):
        child_type = child.get("type", "rectangle")
        if child_type in ("rectangle", "view", "card"):
            children.append(generate_rectangle(child, defaults))
        elif child_type in ("text", "label"):
            children.append(generate_text(child, defaults))
        elif child_type in ("icon", "icon_font"):
            children.append(generate_icon(child, defaults))
        elif child_type == "frame":
            children.append(generate_frame(child, defaults))
        else:
            children.append(generate_rectangle(child, defaults))
    
    if children:
        group["children"] = children
    
    return group

def ui_spec_to_pen(ui_spec: dict) -> dict:
    """将 UI Spec 转换为 Pencil Document"""
    
    # 默认主题
    defaults = {
        "primaryColor": "#007AFF",
        "backgroundColor": "#FFFFFF",
        "textColor": "#000000",
        "spacing": 4
    }
    
    # 如果有 theme 配置，使用它
    if "theme" in ui_spec:
        theme = ui_spec["theme"]
        if "primary" in theme:
            defaults["primaryColor"] = theme["primary"]
        if "background" in theme:
            defaults["backgroundColor"] = theme["background"]
        if "text_primary" in theme:
            defaults["textColor"] = theme["text_primary"]
    
    pen_doc = {
        "version": "2.9"
    }
    
    # 添加主题
    if "themes" in ui_spec:
        pen_doc["themes"] = ui_spec["themes"]
    
    # 添加变量
    if "variables" in ui_spec:
        pen_doc["variables"] = ui_spec["variables"]
    else:
        pen_doc["variables"] = {
            "color.primary": {"type": "color", "value": defaults["primaryColor"]},
            "color.background": {"type": "color", "value": defaults["backgroundColor"]},
            "color.text": {"type": "color", "value": defaults["textColor"]},
            "spacing.base": {"type": "number", "value": defaults["spacing"]}
        }
    
    # 生成 children
    children = []
    
    if "pages" in ui_spec:
        for page_name, page_data in ui_spec["pages"].items():
            if isinstance(page_data, dict):
                page_data["id"] = page_name
                children.append(generate_frame(page_data, defaults))
            elif isinstance(page_data, list):
                # 直接是组件列表
                frame = {
                    "id": page_name,
                    "type": "frame",
                    "width": 390,
                    "height": 844,
                    "clip": True,
                    "children": []
                }
                for comp in page_data:
                    if comp.get("type") == "rectangle":
                        frame["children"].append(generate_rectangle(comp, defaults))
                    elif comp.get("type") == "text":
                        frame["children"].append(generate_text(comp, defaults))
                    elif comp.get("type") == "icon":
                        frame["children"].append(generate_icon(comp, defaults))
                children.append(frame)
    elif "children" in ui_spec:
        # 顶层直接是 children
        for comp in ui_spec["children"]:
            if comp.get("type") == "frame":
                children.append(generate_frame(comp, defaults))
            elif comp.get("type") == "rectangle":
                children.append(generate_rectangle(comp, defaults))
            elif comp.get("type") == "text":
                children.append(generate_text(comp, defaults))
            else:
                children.append(generate_rectangle(comp, defaults))
    else:
        # 尝试把整个 ui_spec 当作一个 frame
        children.append(generate_frame(ui_spec, defaults))
    
    pen_doc["children"] = children
    
    return pen_doc

def generate_single_page(ui_spec: dict, page_name: str) -> dict:
    """从 UI Spec 中提取单个页面生成 .pen"""
    pages = ui_spec.get("pages", {})
    if page_name not in pages:
        print(f"错误: 页面 '{page_name}' 不存在于 ui_spec.pages", file=sys.stderr)
        print(f"可用页面: {list(pages.keys())}", file=sys.stderr)
        sys.exit(1)
    
    page_data = pages[page_name]
    return ui_spec_to_pen({
        "theme": ui_spec.get("theme", {}),
        "pages": {page_name: page_data}
    })

def generate_all_pages(ui_spec: dict, output_dir: Path):
    """从 UI Spec 中提取所有页面分别生成 .pen 文件"""
    pages = ui_spec.get("pages", {})
    if not pages:
        print("错误: ui_spec.pages 为空", file=sys.stderr)
        sys.exit(1)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    for page_name, page_data in pages.items():
        pen_doc = ui_spec_to_pen({
            "theme": ui_spec.get("theme", {}),
            "variables": ui_spec.get("variables", {}),
            "pages": {page_name: page_data}
        })
        
        output_path = output_dir / f"{page_name}.pen"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(pen_doc, f, indent=2, ensure_ascii=False)
        
        print(f"✅ 生成 {output_path}")
    
    print(f"\n共生成 {len(pages)} 个 .pen 文件")

def main():
    parser = argparse.ArgumentParser(description="Pencil .pen 文件生成器")
    parser.add_argument("input", help="输入的 UI Spec JSON 文件或 /dev/stdin")
    parser.add_argument("-o", "--output", help="输出的 .pen 文件路径（或目录，当使用 --all-pages 时）")
    parser.add_argument("-p", "--pretty", action="store_true", help="格式化输出")
    parser.add_argument("--page", help="只生成指定页面")
    parser.add_argument("--all-pages", action="store_true", help="为每个页面生成单独的 .pen 文件")
    
    args = parser.parse_args()
    
    # 读取输入
    input_path = Path(args.input)
    
    if str(input_path) == "/dev/stdin" or str(input_path) == "-":
        ui_spec = json.load(sys.stdin)
    elif not input_path.exists():
        print(f"错误: 文件不存在 {args.input}", file=sys.stderr)
        sys.exit(1)
    else:
        with open(input_path, "r", encoding="utf-8") as f:
            ui_spec = json.load(f)
    
    # 处理 --all-pages
    if args.all_pages:
        if not args.output:
            print("错误: 使用 --all-pages 时必须指定 --output 目录", file=sys.stderr)
            sys.exit(1)
        generate_all_pages(ui_spec, Path(args.output))
        return
    
    # 生成 .pen
    if args.page:
        pen_doc = generate_single_page(ui_spec, args.page)
    else:
        pen_doc = ui_spec_to_pen(ui_spec)
    
    # 输出
    if args.output:
        output_path = args.output
    elif str(input_path) == "/dev/stdin":
        output_path = "output.pen"
    else:
        output_path = str(Path(args.input).with_suffix(".pen"))
    
    if args.pretty:
        output = json.dumps(pen_doc, indent=2, ensure_ascii=False)
    else:
        output = json.dumps(pen_doc, ensure_ascii=False)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(output)
    
    print(f"✅ 生成 .pen 文件: {output_path}")

if __name__ == "__main__":
    main()
