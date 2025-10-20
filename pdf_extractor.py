#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Text Extractor with Arabic Support
Extracts text from PDF files while preserving Arabic content
"""

import sys
import os
from pathlib import Path
import PyPDF2
import pdfplumber


class PDFTextExtractor:
    """Extract text from PDF files with proper Arabic encoding support"""
    
    def __init__(self, pdf_path):
        """
        Initialize the PDF extractor
        
        Args:
            pdf_path (str): Path to the PDF file
        """
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        if not self.pdf_path.suffix.lower() == '.pdf':
            raise ValueError(f"File must be a PDF: {pdf_path}")
    
    def extract_with_pypdf2(self):
        """
        Extract text using PyPDF2 library
        
        Returns:
            str: Extracted text content
        """
        text_content = []
        
        try:
            with open(self.pdf_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                total_pages = len(pdf_reader.pages)
                
                print(f"Processing {total_pages} pages with PyPDF2...")
                
                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    
                    if text:
                        text_content.append(f"\n--- Page {page_num + 1} ---\n")
                        text_content.append(text)
                
                return ''.join(text_content)
        
        except Exception as e:
            print(f"Error with PyPDF2: {e}")
            return None
    
    def extract_with_pdfplumber(self):
        """
        Extract text using pdfplumber library (better for complex layouts and Arabic)
        
        Returns:
            str: Extracted text content
        """
        text_content = []
        
        try:
            with pdfplumber.open(self.pdf_path) as pdf:
                total_pages = len(pdf.pages)
                
                print(f"Processing {total_pages} pages with pdfplumber...")
                
                for page_num, page in enumerate(pdf.pages, start=1):
                    text = page.extract_text()
                    
                    if text:
                        text_content.append(f"\n--- Page {page_num} ---\n")
                        text_content.append(text)
                
                return ''.join(text_content)
        
        except Exception as e:
            print(f"Error with pdfplumber: {e}")
            return None
    
    def extract_text(self, method='pdfplumber'):
        """
        Extract text from PDF using specified method
        
        Args:
            method (str): Extraction method ('pdfplumber' or 'pypdf2')
        
        Returns:
            str: Extracted text content
        """
        if method == 'pdfplumber':
            text = self.extract_with_pdfplumber()
            if text is None:
                print("Falling back to PyPDF2...")
                text = self.extract_with_pypdf2()
        else:
            text = self.extract_with_pypdf2()
            if text is None:
                print("Falling back to pdfplumber...")
                text = self.extract_with_pdfplumber()
        
        return text if text else ""
    
    def save_to_file(self, output_path, text_content):
        """
        Save extracted text to file with UTF-8 encoding (preserves Arabic)
        
        Args:
            output_path (str): Path to output text file
            text_content (str): Text content to save
        """
        output_path = Path(output_path)
        
        try:
            # Use UTF-8 encoding to preserve Arabic characters
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text_content)
            
            print(f"\n✓ Text successfully saved to: {output_path}")
            print(f"  File size: {output_path.stat().st_size} bytes")
            
        except Exception as e:
            print(f"Error saving file: {e}")
            raise


def main():
    """Main function to run the PDF text extractor"""
    
    print("=" * 60)
    print("PDF Text Extractor with Arabic Support")
    print("=" * 60)
    
    # Check command line arguments
    if len(sys.argv) < 2:
        print("\nUsage: python pdf_extractor.py <pdf_file> [output_file] [method]")
        print("\nArguments:")
        print("  pdf_file     : Path to the PDF file to extract")
        print("  output_file  : (Optional) Path to save extracted text")
        print("                 Default: same name as PDF with .txt extension")
        print("  method       : (Optional) Extraction method: 'pdfplumber' or 'pypdf2'")
        print("                 Default: pdfplumber")
        print("\nExample:")
        print("  python pdf_extractor.py document.pdf")
        print("  python pdf_extractor.py document.pdf output.txt")
        print("  python pdf_extractor.py document.pdf output.txt pypdf2")
        sys.exit(1)
    
    # Get arguments
    pdf_file = sys.argv[1]
    
    # Set output file (default: same name with .txt extension)
    if len(sys.argv) >= 3:
        output_file = sys.argv[2]
    else:
        output_file = Path(pdf_file).stem + '.txt'
    
    # Set extraction method
    method = sys.argv[3] if len(sys.argv) >= 4 else 'pdfplumber'
    
    try:
        # Create extractor instance
        print(f"\nInput PDF: {pdf_file}")
        print(f"Output file: {output_file}")
        print(f"Method: {method}\n")
        
        extractor = PDFTextExtractor(pdf_file)
        
        # Extract text
        text_content = extractor.extract_text(method=method)
        
        if not text_content:
            print("\n⚠ Warning: No text was extracted from the PDF")
            print("  The PDF might be image-based or encrypted")
            sys.exit(1)
        
        # Save to file
        extractor.save_to_file(output_file, text_content)
        
        # Display preview
        print("\n" + "=" * 60)
        print("Preview (first 500 characters):")
        print("=" * 60)
        print(text_content[:500])
        if len(text_content) > 500:
            print("\n... (truncated)")
        
        print("\n" + "=" * 60)
        print("✓ Extraction completed successfully!")
        print("=" * 60)
        
    except FileNotFoundError as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
