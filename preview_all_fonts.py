#!/usr/bin/env python3
"""Preview all available fonts"""
from styles.fonts import FontManager
import config


def main():
    print("=" * 70)
    print("VCL Animation - All Font Styles Preview")
    print("=" * 70)
    print()
    print(f"Total fonts: {len(config.FONTS)}")
    print(f"Text: {config.TEXT}")
    print()

    font_manager = FontManager(config.FONTS)

    for i, font in enumerate(config.FONTS, 1):
        print(f"[{i}/{len(config.FONTS)}] Font: {font}")
        print("-" * 70)
        try:
            lines = font_manager.render_text(config.TEXT, font)
            for line in lines:
                print(line)
        except Exception as e:
            print(f"Error rendering font: {e}")
        print()

    print("=" * 70)
    print("Preview complete! Run 'python3 main.py' to see the animation")
    print("=" * 70)


if __name__ == "__main__":
    main()
