#!/usr/bin/env python3
"""Find all large fonts"""
import pyfiglet

text = "VCL"

# Get all available fonts
all_fonts = pyfiglet.FigletFont.getFonts()

# Test each font and measure size
font_sizes = []

for font_name in all_fonts:
    try:
        fig = pyfiglet.Figlet(font=font_name)
        result = fig.renderText(text)
        lines = result.split('\n')

        # Remove trailing empty lines
        while lines and not lines[-1].strip():
            lines.pop()

        if not lines:
            continue

        height = len(lines)
        width = max(len(line) for line in lines)

        # Only keep fonts with slant-like characters (/, \, |, _)
        sample = '\n'.join(lines)
        has_slant = '/' in sample or '\\' in sample

        if has_slant:
            font_sizes.append((width * height, width, height, font_name, lines))

    except:
        continue

# Sort by total size (width * height)
font_sizes.sort(reverse=True)

# Show top 15 largest slant-style fonts
print("Top 15 largest slant-style fonts:")
print("="*70)

for i, (total, width, height, font_name, lines) in enumerate(font_sizes[:15], 1):
    print(f"\n{i}. {font_name} - Size: {width}×{height} (Total: {total})")
    print("-"*70)
    for line in lines:
        print(line)
    print()
