<div align="right">
  语言:
  <a title="English" href="../README.md">English</a> | 
  <a title="简体中文" href="README_zh-CN.md">简体中文</a> | 
</div>

# Minecraft_NBT_extractor

**Minecraft_NBT_extractor** 用于解析和提取Minecraft NBT数据文件，将二进制NBT格式文件转换为JSON格式。


## 安装

将仓库克隆到本地机器：

```sh
git clone <repository_url>
cd <repository_directory>
```

安装所需的依赖：

```sh
pip install nbtlib
```

## 使用方法

### 解析单个NBT文件

```bash
python nbtlib_extractor.py -f your_file.dat
```

默认情况下，输出将保存为同一目录下的`your_file.json`。

### 批量处理目录中的所有.dat文件

```bash
python nbtlib_extractor.py -d your_directory
```

所有解析的文件将保存在一个新的带时间戳的目录中，命名为`nbt_export_YYYYMMDD_HHMMSS`。

### 指定输出格式

你可以在JSON和文本格式之间选择：

```bash
# JSON格式（默认）
python nbtlib_extractor.py -f your_file.dat -fmt json

# 文本格式
python nbtlib_extractor.py -f your_file.dat -fmt text
```

### 指定输出文件路径

```bash
python nbtlib_extractor.py -f your_file.dat -o custom_output.json
```

## 许可证

[AGPL-3.0](../LICENSE)