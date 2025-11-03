<div align="right">
  Language:
  <a title="English" href="README.md">English</a> | 
  <a title="简体中文" href="docs/README_zh-CN.md">简体中文</a> | 
</div>

# Minecraft_NBT_extractor

**Minecraft_NBT_extractor** is used to parse and extract Minecraft NBT data files, converting binary NBT format files to JSON format.

## Installation

Clone the repository to your local machine:

```sh
git clone <repository_url>
cd <repository_directory>
```

Install the required dependencies:

```sh
pip install nbtlib
```

## Usage

### Parse a Single NBT File

```bash
python nbtlib_extractor.py -f your_file.dat
```

By default, the output will be saved as `your_file.json` in the same directory.

### Batch Process All .dat Files in a Directory

```bash
python nbtlib_extractor.py -d your_directory
```

All parsed files will be saved in a new timestamped directory named `nbt_export_YYYYMMDD_HHMMSS`.

### Specify Output Format

You can choose between JSON and text formats:

```bash
# JSON format (default)
python nbtlib_extractor.py -f your_file.dat -fmt json

# Text format
python nbtlib_extractor.py -f your_file.dat -fmt text
```

### Specify Output File Path

```bash
python nbtlib_extractor.py -f your_file.dat -o custom_output.json
```

## License

[AGPL-3.0](LICENSE)
