#!/usr/bin/env python3
"""
批量提取 PPTX 文件中的文字并输出为 Markdown 文件
每个 PPTX 文件对应一个 MD 文件
"""

import os
import sys
from pathlib import Path

try:
    from pptx import Presentation
except ImportError:
    print("错误: 需要安装 python-pptx 库")
    print("请运行: pip install python-pptx")
    sys.exit(1)


def extract_text_from_pptx(pptx_path):
    """从 PPTX 文件中提取所有文字内容"""
    prs = Presentation(pptx_path)
    slides_content = []
    
    for slide_num, slide in enumerate(prs.slides, start=1):
        slide_text = []
        slide_text.append(f"## 幻灯片 {slide_num}\n")
        
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                slide_text.append(shape.text.strip())
        
        if len(slide_text) > 1:  # 如果有内容（除了标题）
            slides_content.append("\n\n".join(slide_text))
    
    return "\n\n---\n\n".join(slides_content)


def convert_pptx_to_md(input_dir, output_dir):
    """批量转换目录中的所有 PPTX 文件为 MD 文件"""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    
    # 创建输出目录
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 查找所有 PPTX 文件
    pptx_files = list(input_path.glob("*.pptx")) + list(input_path.glob("*.PPTX"))
    
    if not pptx_files:
        print(f"在 {input_dir} 中没有找到 PPTX 文件")
        return
    
    print(f"找到 {len(pptx_files)} 个 PPTX 文件\n")
    
    for pptx_file in pptx_files:
        try:
            print(f"正在处理: {pptx_file.name}...")
            
            # 提取文字
            content = extract_text_from_pptx(pptx_file)
            
            # 生成 MD 文件名
            md_filename = pptx_file.stem + ".md"
            md_path = output_path / md_filename
            
            # 写入 MD 文件
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(f"# {pptx_file.stem}\n\n")
                f.write(content)
            
            print(f"  ✓ 已生成: {md_path}\n")
            
        except Exception as e:
            print(f"  ✗ 处理失败: {e}\n")


def main():
    if len(sys.argv) < 2:
        print("用法:")
        print(f"  {sys.argv[0]} <PPTX目录> [输出目录]")
        print("\n示例:")
        print(f"  {sys.argv[0]} ./presentations")
        print(f"  {sys.argv[0]} ./presentations ./output")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "./output"
    
    if not os.path.exists(input_dir):
        print(f"错误: 目录不存在: {input_dir}")
        sys.exit(1)
    
    convert_pptx_to_md(input_dir, output_dir)
    print("完成！")


if __name__ == "__main__":
    main()
