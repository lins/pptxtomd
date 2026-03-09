# PPTX 转 Markdown 工具

批量提取 PPTX 文件中的文字内容并输出为 Markdown 文件。

## 快速开始

### 1. 设置虚拟环境（推荐）

```bash
# 运行设置脚本（自动创建虚拟环境并安装依赖）
./setup.sh
```

### 2. 手动设置（可选）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

### 激活虚拟环境

```bash
source venv/bin/activate
```

### 基本用法

```bash
python pptx_to_md.py <PPTX目录> [输出目录]
```

### 示例

1. 将当前目录的 PPTX 文件转换到 `./output` 目录：

```bash
python pptx_to_md.py . ./output
```

2. 将 `presentations` 目录的 PPTX 文件转换到默认输出目录：

```bash
python pptx_to_md.py ./presentations
```

3. 指定输入和输出目录：

```bash
python pptx_to_md.py ./my_ppts ./my_markdown
```

## 功能特点

- 批量处理目录中的所有 PPTX 文件
- 每个 PPTX 文件生成一个对应的 MD 文件
- 按幻灯片顺序提取文字内容
- 自动创建输出目录
- 支持中文文件名

## 输出格式

生成的 Markdown 文件格式：

```markdown
# 文件名

## 幻灯片 1

幻灯片内容...

---

## 幻灯片 2

幻灯片内容...
```

## 注意事项

- 只提取文字内容，不包含图片、图表等元素
- 文件名保持与原 PPTX 文件相同（扩展名改为 .md）
- 如果输出目录不存在，会自动创建
- 使用完毕后可以运行 `deactivate` 退出虚拟环境

## 编译为 Windows 可执行文件

### 在 Windows 系统上编译（推荐）

```batch
# 运行编译脚本
build_windows.bat
```

编译完成后，可执行文件位于 `dist/pptx_to_md.exe`

### 使用可执行文件

```batch
# 直接运行，无需安装 Python
pptx_to_md.exe <PPTX目录> [输出目录]

# 示例
pptx_to_md.exe C:\presentations C:\output
```

### 在 Linux 上交叉编译（不推荐）

```bash
./build_windows.sh
```

注意：在 Linux 上编译的 Windows 可执行文件可能无法正常运行，建议在 Windows 系统上编译。
