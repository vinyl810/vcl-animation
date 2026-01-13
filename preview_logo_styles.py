#!/usr/bin/env python3
"""Preview different VCL logo styles"""
from styles.vcl_logo import get_vcl_logo


def main():
    styles = ['solid', 'light', 'outline']

    print("=" * 90)
    print("VCL Logo - All Style Variations")
    print("=" * 90)
    print()

    for style in styles:
        print(f"Style: {style.upper()}")
        print("-" * 90)
        logo = get_vcl_logo(style)
        for line in logo:
            print(line)
        print()
        print()

    print("=" * 90)
    print("To change the style:")
    print("  1. Open: styles/fonts.py")
    print("  2. Find: self.vcl_logo_style = 'solid'")
    print("  3. Change to: 'light' or 'outline'")
    print("=" * 90)


if __name__ == "__main__":
    main()
