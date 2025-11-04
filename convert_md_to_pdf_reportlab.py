#!/usr/bin/env python3
"""
Markdown to PDF Converter using ReportLab (pure Python, no system dependencies)

This script crawls through state directories and election date folders,
converting all markdown files to PDFs while preserving the directory structure.

Requirements:
    pip install markdown2 reportlab
"""

import os
import sys
from pathlib import Path
from typing import List
import markdown2
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from html.parser import HTMLParser
from io import StringIO


class HTMLToReportLab(HTMLParser):
    """Convert HTML to ReportLab flowables."""
    
    def __init__(self):
        super().__init__()
        self.styles = getSampleStyleSheet()
        self.flowables = []
        self.current_text = []
        self.current_style = self.styles['Normal']
        self.in_heading = False
        self.heading_level = 0
        
    def handle_starttag(self, tag, attrs):
        if tag in ['h1', 'h2', 'h3', 'h4']:
            self.in_heading = True
            self.heading_level = int(tag[1])
            self.current_style = self.styles[f'Heading{self.heading_level}']
        elif tag == 'p':
            self.current_style = self.styles['Normal']
        elif tag == 'strong' or tag == 'b':
            pass  # Handle in text
        elif tag == 'em' or tag == 'i':
            pass  # Handle in text
            
    def handle_endtag(self, tag):
        if tag in ['h1', 'h2', 'h3', 'h4', 'p']:
            if self.current_text:
                text = ''.join(self.current_text).strip()
                if text:
                    try:
                        para = Paragraph(text, self.current_style)
                        self.flowables.append(para)
                        self.flowables.append(Spacer(1, 0.2*inch))
                    except Exception as e:
                        # Fallback for problematic text
                        print(f"Warning: Could not create paragraph: {e}", file=sys.stderr)
                self.current_text = []
            self.in_heading = False
            self.current_style = self.styles['Normal']
            
    def handle_data(self, data):
        self.current_text.append(data)
        
    def get_flowables(self):
        return self.flowables


def find_markdown_files(root_dir: Path) -> List[Path]:
    """
    Recursively find all markdown files in the directory structure.
    Ignores README.md and anything in the docs/ folder.
    
    Args:
        root_dir: Root directory to search
        
    Returns:
        List of Path objects for markdown files
    """
    markdown_files = []
    for md_file in root_dir.rglob("*.md"):
        if md_file.is_file():
            # Skip README.md
            if md_file.name.upper() == "README.MD":
                continue
            # Skip anything in docs folder
            if "docs" in md_file.parts:
                continue
            markdown_files.append(md_file)
    return markdown_files


def convert_markdown_to_pdf(md_path: Path, output_path: Path) -> bool:
    """
    Convert a markdown file to PDF using ReportLab.
    
    Args:
        md_path: Path to the markdown file
        output_path: Path for the output PDF file
        
    Returns:
        True if conversion successful, False otherwise
    """
    try:
        # Read markdown content
        with open(md_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown2.markdown(
            md_content,
            extras=[
                'fenced-code-blocks',
                'tables',
                'header-ids',
                'task_list',
                'strike',
                'footnotes',
                'smarty-pants'
            ]
        )
        
        # Create output directory if it doesn't exist
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Create PDF
        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            rightMargin=inch,
            leftMargin=inch,
            topMargin=inch,
            bottomMargin=inch
        )
        
        # Parse HTML and create flowables
        parser = HTMLToReportLab()
        parser.feed(html_content)
        flowables = parser.get_flowables()
        
        if not flowables:
            # Fallback: create simple text paragraphs
            styles = getSampleStyleSheet()
            for line in md_content.split('\n'):
                if line.strip():
                    flowables.append(Paragraph(line, styles['Normal']))
                    flowables.append(Spacer(1, 0.1*inch))
        
        # Build PDF
        doc.build(flowables)
        
        return True
        
    except Exception as e:
        print(f"Error converting {md_path}: {e}", file=sys.stderr)
        return False


def main():
    """Main execution function."""
    # Get the script's directory (root of the project)
    script_dir = Path(__file__).parent.resolve()
    
    print(f"Scanning for markdown files in: {script_dir}")
    print("-" * 60)
    
    # Find all markdown files
    markdown_files = find_markdown_files(script_dir)
    
    if not markdown_files:
        print("No markdown files found.")
        return
    
    print(f"Found {len(markdown_files)} markdown file(s):")
    for md_file in markdown_files:
        rel_path = md_file.relative_to(script_dir)
        print(f"  - {rel_path}")
    
    print("-" * 60)
    print("Converting to PDF...")
    print()
    
    # Convert each markdown file to PDF
    success_count = 0
    fail_count = 0
    
    for md_file in markdown_files:
        # Create output path (same location, .pdf extension)
        pdf_path = md_file.with_suffix('.pdf')
        
        # Get relative paths for display
        rel_md = md_file.relative_to(script_dir)
        rel_pdf = pdf_path.relative_to(script_dir)
        
        print(f"Converting: {rel_md}")
        print(f"       to: {rel_pdf}")
        
        if convert_markdown_to_pdf(md_file, pdf_path):
            print(f"    ✓ Success")
            success_count += 1
        else:
            print(f"    ✗ Failed")
            fail_count += 1
        
        print()
    
    # Print summary
    print("-" * 60)
    print(f"Conversion complete!")
    print(f"  Successful: {success_count}")
    print(f"  Failed:     {fail_count}")
    print(f"  Total:      {len(markdown_files)}")


if __name__ == "__main__":
    main()
