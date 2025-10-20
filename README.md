# PDF Text Extractor with Arabic Support

A Python application that extracts text from PDF files while preserving Arabic content and special characters.

## Features

- ✅ **Arabic Content Preservation**: Uses UTF-8 encoding to maintain Arabic text integrity
- ✅ **Multiple Extraction Methods**: Supports both `pdfplumber` and `PyPDF2` libraries
- ✅ **Automatic Fallback**: If one method fails, automatically tries the other
- ✅ **Page-by-Page Extraction**: Clearly marks content from each page
- ✅ **Command-Line Interface**: Easy to use from terminal
- ✅ **Error Handling**: Robust error handling and informative messages

## Installation

1. **Install Python** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Install Dependencies**:
   ```bash
   cd pdf_text_extractor
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Extract text from a PDF file (output will be saved as `filename.txt`):

```bash
python pdf_extractor.py document.pdf
```

### Specify Output File

Extract text and save to a specific file:

```bash
python pdf_extractor.py document.pdf output.txt
```

### Choose Extraction Method

Use a specific extraction method (`pdfplumber` or `pypdf2`):

```bash
python pdf_extractor.py document.pdf output.txt pdfplumber
```

or

```bash
python pdf_extractor.py document.pdf output.txt pypdf2
```

## Command-Line Arguments

```
python pdf_extractor.py <pdf_file> [output_file] [method]
```

- **pdf_file** (required): Path to the PDF file to extract
- **output_file** (optional): Path to save extracted text (default: same name as PDF with .txt extension)
- **method** (optional): Extraction method - `pdfplumber` (default) or `pypdf2`

## Examples

```bash
# Extract from Arabic document
python pdf_extractor.py arabic_document.pdf

# Extract with custom output name
python pdf_extractor.py report.pdf extracted_report.txt

# Use PyPDF2 method
python pdf_extractor.py document.pdf output.txt pypdf2
```

## How It Works

1. **UTF-8 Encoding**: All text files are saved with UTF-8 encoding to preserve Arabic characters
2. **Dual Library Support**: 
   - `pdfplumber`: Better for complex layouts and Arabic text (default)
   - `PyPDF2`: Alternative method, good for standard PDFs
3. **Automatic Fallback**: If the primary method fails, it automatically tries the alternative
4. **Page Markers**: Each page's content is clearly marked in the output file

## Output Format

The extracted text file will contain:

```
--- Page 1 ---
[Content from page 1]

--- Page 2 ---
[Content from page 2]

...
```

## Troubleshooting

### No text extracted
- The PDF might be image-based (scanned document) - consider using OCR tools
- The PDF might be encrypted or password-protected

### Garbled Arabic text
- Make sure you're opening the output file with a UTF-8 compatible text editor
- Recommended editors: VS Code, Notepad++, Sublime Text

### Installation errors
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

## Requirements

- Python 3.7 or higher
- PyPDF2 3.0.1
- pdfplumber 0.10.3

## License

This project is open source and available for personal and commercial use.

## Notes

- The application preserves the original text layout as much as possible
- For best results with Arabic PDFs, use the `pdfplumber` method (default)
- Output files are always saved with UTF-8 encoding to ensure Arabic compatibility
