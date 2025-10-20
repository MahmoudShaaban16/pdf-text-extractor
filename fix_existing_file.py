#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fix reversed Arabic text in an existing text file
"""

import sys
import re
from pathlib import Path


def contains_arabic(text):
    """Check if text contains Arabic characters"""
    arabic_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]')
    return bool(arabic_pattern.search(text))


def fix_arabic_text(text):
    """
    Fix reversed Arabic text by reversing lines that contain Arabic
    
    Args:
        text (str): Text with reversed Arabic
    
    Returns:
        str: Text with corrected Arabic direction
    """
    lines = text.split('\n')
    fixed_lines = []
    
    for line in lines:
        # Check if line contains Arabic characters
        if contains_arabic(line):
            # Reverse the entire line
            fixed_line = line[::-1]
            fixed_lines.append(fixed_line)
        else:
            # Keep non-Arabic lines as is
            fixed_lines.append(line)
    
    return '\n'.join(fixed_lines)


def main():
    """Main function"""
    
    if len(sys.argv) < 2:
        print("Usage: python fix_existing_file.py <input_file> [output_file]")
        print("\nExample:")
        print("  python fix_existing_file.py kaccc.txt kaccc_fixed.txt")
        sys.exit(1)
    
    input_file = Path(sys.argv[1])
    
    if not input_file.exists():
        print(f"Error: File not found: {input_file}")
        sys.exit(1)
    
    # Set output file
    if len(sys.argv) >= 3:
        output_file = Path(sys.argv[2])
    else:
        output_file = input_file.parent / f"{input_file.stem}_fixed{input_file.suffix}"
    
    print(f"Input file: {input_file}")
    print(f"Output file: {output_file}")
    print("\nProcessing...")
    
    try:
        # Read the file
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix Arabic text
        fixed_content = fix_arabic_text(content)
        
        # Save to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print(f"\n✓ Fixed text saved to: {output_file}")
        print(f"  File size: {output_file.stat().st_size} bytes")
        
        # Show preview
        print("\n" + "=" * 60)
        print("Preview (first 500 characters):")
        print("=" * 60)
        print(fixed_content[:500])
        if len(fixed_content) > 500:
            print("\n... (truncated)")
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
