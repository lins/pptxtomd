#!/bin/bash
# 设置 Python 虚拟环境并安装依赖

echo "创建虚拟环境..."
python3 -m venv venv

echo "激活虚拟环境并安装依赖..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✓ 虚拟环境设置完成！"
echo ""
echo "使用方法："
echo "  1. 激活虚拟环境: source venv/bin/activate"
echo "  2. 运行脚本: python pptx_to_md.py <PPTX目录> [输出目录]"
echo "  3. 退出虚拟环境: deactivate"
