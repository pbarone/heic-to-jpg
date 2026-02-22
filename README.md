# HEIC to JPG Converter

A simple Python command-line application that converts HEIC image files to JPG format.

## Features

- Converts all HEIC files in a specified folder to JPG
- Saves converted files in the same folder
- Shows progress and success status for each file
- Simple error handling - displays errors for unconvertible files and continues processing

## Requirements

- Python 3.10 or higher
- uv (Python package manager)

## Installation

1. Clone or download this repository

2. Install uv if you haven't already:
   ```bash
   # On macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # On Windows
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

3. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the converter:

```bash
uv run heic_to_jpg.py
```

The application will:
1. Prompt you to enter a folder path
2. Scan the folder for HEIC files
3. Convert each HEIC file to JPG
4. Display progress and results

## Example

```
$ uv run heic_to_jpg.py
Enter the folder path containing HEIC files: /path/to/photos
Converting photo1.heic...
✓ Successfully converted photo1.heic to photo1.jpg
Converting photo2.heic...
✓ Successfully converted photo2.heic to photo2.jpg
Conversion complete! Successfully converted 2 files.
```

## License

MIT
