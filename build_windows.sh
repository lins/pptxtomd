#!/bin/bash
# 编译 Windows 可执行文件

echo "确保虚拟环境已激活并安装了 PyInstaller..."

if [ ! -d "venv" ]; then
    echo "错误: 虚拟环境不存在，请先运行 ./setup.sh"
    exit 1
fi

source venv/bin/activate

# 安装 PyInstaller（如果还没安装）
pip install pyinstaller

echo ""
echo "开始编译 Windows 可执行文件..."
echo ""

# 使用 PyInstaller 编译
pyinstaller --onefile \
    --name pptx_to_md \
    --console \
    --clean \
    pptx_to_md.py

echo ""
echo "✓ 编译完成！"
echo ""
echo "可执行文件位置: dist/pptx_to_md.exe"
echo ""
echo "注意: 在 Linux 上编译的 .exe 文件可能无法在 Windows 上运行"
echo "建议在 Windows 系统上运行 build_windows.bat 进行编译"
