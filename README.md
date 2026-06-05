# Rounder

A simple command-line tool to round the corners of images.

## Installation

You can install Rounder locally in editable mode:

```bash
pip install -e .
```

## Usage

Run the `rounder` command with the input path, output path, and optional corner radius:

```bash
rounder input.jpg output.png --radius 50
```

### Arguments

- `input`: Path to the input image (e.g., `.jpg`, `.png`).
- `output`: Path where the rounded image will be saved (should be `.png` to support transparency).
- `-r`, `--radius`: The radius of the rounded corners (default is 20).

## Requirements

- Python 3.8+
- Pillow
