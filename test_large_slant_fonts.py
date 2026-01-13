#!/usr/bin/env python3
"""Test large slant-style fonts"""
import pyfiglet

# Fonts that have slant/diagonal style but are larger
large_slant_fonts = [
    'slant',
    'banner',
    'banner3',
    'banner4',
    'speed',
    'cyberlarge',
    'larry3d',
    'isometric1',
    'isometric2',
    'isometric3',
    'isometric4',
]

text = "VCL"

for font_name in large_slant_fonts:
    try:
        fig = pyfiglet.Figlet(font=font_name)
        result = fig.renderText(text)
        lines = result.split('\n')

        # Remove trailing empty lines
        while lines and not lines[-1].strip():
            lines.pop()

        height = len(lines)
        width = max(len(line) for line in lines) if lines else 0

        print(f"\n{'='*60}")
        print(f"Font: {font_name} (Size: {width}x{height})")
        print('='*60)
        for line in lines:
            print(line)

    except pyfiglet.FontNotFound:
        print(f"\n{font_name}: Font not found")
