# Election Document Converter

This tool converts markdown election documents to professionally formatted PDFs.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### System Dependencies

WeasyPrint requires some system libraries. Install them based on your OS:

**macOS:**
```bash
brew install python3 cairo pango gdk-pixbuf libffi
```

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-pip python3-cffi python3-brotli libpango-1.0-0 libpangoft2-1.0-0
```

**Windows:**
Download and install GTK3 from: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer

## Usage

Simply run the conversion script from the root directory:

```bash
python convert_md_to_pdf.py
```

Or make it executable and run directly:

```bash
chmod +x convert_md_to_pdf.py
./convert_md_to_pdf.py
```

## Features

- **Automatic Discovery**: Recursively finds all `.md` files in the directory structure
- **Professional Styling**: Applies clean, readable PDF formatting
- **Preserves Structure**: Maintains the directory organization
- **Progress Reporting**: Shows conversion status for each file
- **Error Handling**: Reports failures without stopping the entire process

## Directory Structure

The script expects and preserves this structure:

```
decent/
├── convert_md_to_pdf.py
├── requirements.txt
├── README.md
└── {state}/
    └── {election-date}/
        ├── {state}-election-{date}.md
        └── {state}-election-{date}.pdf  (generated)
```

## Output

PDFs are created in the same directory as their source markdown files with the same filename but `.pdf` extension.

Example:
- Input: `pennsylvania/Nov-4-2025/pa-election-nov-4-2025.md`
- Output: `pennsylvania/Nov-4-2025/pa-election-nov-4-2025.pdf`

## Styling

The generated PDFs include:
- Letter-size pages with 1-inch margins
- Professional serif font (Georgia/Times New Roman)
- Hierarchical heading styles
- Syntax-highlighted code blocks
- Formatted tables and lists
- Styled blockquotes and links
