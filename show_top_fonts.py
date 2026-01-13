#!/usr/bin/env python3
"""Show top large slant fonts"""
import pyfiglet

text = "VCL"

fonts = [
    ('alpha', 67, 21),
    ('slant_relief', 63, 9),
    ('calgphy2', 52, 18),
    ('isometric2', 42, 11),
    ('3d_diagonal', 34, 15),
    ('larry3d', 28, 7),  # current
]

for font_name, w, h in fonts:
    try:
        fig = pyfiglet.Figlet(font=font_name)
        result = fig.renderText(text)
        lines = result.split('\n')

        while lines and not lines[-1].strip():
            lines.pop()

        print(f"\n{'='*70}")
        print(f"{font_name} - {w}×{h}")
        print('='*70)
        for line in lines:
            print(line)
    except:
        print(f"{font_name}: Error")
