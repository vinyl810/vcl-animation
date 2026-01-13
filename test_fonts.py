#!/usr/bin/env python3
"""Test various pyfiglet fonts to find the best ones"""
import pyfiglet

# Test fonts that typically use /, \, _, | instead of #
test_fonts = [
    'slant',
    'doom',
    'starwars',
    'big',
    'speed',
    'univers',
    'lean',
    'isometric1',
    'isometric2',
    'isometric3',
    'colossal',
    'graffiti',
    'larry3d',
    'ogre',
    'small',
    'smslant',
    'cyberlarge',
    'epic',
    'avatar',
    'Crawford2',
    'poison',
    'ghost',
    'modular',
    'rectangles',
    'rounded',
    'shadow',
    'slscript',
    'tinker-toy',
    'weird'
]

text = "VCL"

print("=" * 70)
print("Testing fonts with /, \\, _, | characters (no # characters)")
print("=" * 70)
print()

good_fonts = []

for font in test_fonts:
    try:
        fig = pyfiglet.Figlet(font=font)
        result = fig.renderText(text)

        # Check if it uses # character
        if '#' in result:
            continue

        # Check if it's not too large
        lines = result.split('\n')
        if len(lines) > 15:  # Skip very tall fonts
            continue

        max_width = max(len(line) for line in lines if line.strip())
        if max_width > 80:  # Skip very wide fonts
            continue

        good_fonts.append(font)
        print(f"Font: {font}")
        print("-" * 70)
        print(result)
        print()

    except:
        pass

print("=" * 70)
print(f"Found {len(good_fonts)} good fonts:")
print(good_fonts)
print("=" * 70)
