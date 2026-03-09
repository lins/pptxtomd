@echo off
REM 在 Windows 上编译可执行文件

echo 检查虚拟环境...

if not exist "venv\" (
    echo 创建虚拟环境...
    python -m venv venv
)

echo 激活虚拟环境并安装依赖...
call venv\Scripts\activate.bat

echo 安装依赖...
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo 开始编译可执行文件...
echo.

REM 使用 PyInstaller 编译
pyinstaller --onefile --name pptx_to_md --console --clean pptx_to_md.py

echo.
echo 编译完成！
echo.
echo 可执行文件位置: dist\pptx_to_md.exe
echo.
echo 使用方法:
echo   pptx_to_md.exe ^<PPTX目录^> [输出目录]
echo.
pause
