#!/bin/bash
# Wrapper script to run the markdown to PDF converter

# Run the conversion script with the virtual environment Python
./venv/bin/python convert_md_to_pdf_reportlab.py "$@"
