# Claude Notes - Decent Project

## Project Overview
This project converts markdown election documents to PDF format for distribution.

## Technical Setup
- **Python**: 3.12
- **Virtual Environment**: `venv/`
- **PDF Library**: ReportLab (pure Python, no system dependencies)
- **Markdown Parser**: markdown2

## Converter Behavior
- Scans recursively for `.md` files
- Ignores `README.md`
- Ignores anything in `docs/` folder
- Outputs PDFs in same location as source markdown files

## Directory Structure
```
decent/
├── docs/              # Notes and documentation (ignored by converter)
├── venv/              # Python virtual environment
├── pennsylvania/      # State-specific folders
│   └── Nov-4-2025/    # Election date folders
│       ├── pa-election-nov-4-2025.md
│       └── pa-election-nov-4-2025.pdf
├── convert_md_to_pdf_reportlab.py
└── run_converter.sh
```

## Usage
```bash
./run_converter.sh
```

## Notes
- WeasyPrint was attempted but had macOS system library dependency issues
- ReportLab chosen as pure Python alternative
- Successfully converts markdown with headers, paragraphs, and basic formatting
