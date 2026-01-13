#!/usr/bin/env python3
"""
Simple demo to show what the animation looks like without curses
Shows each effect's ASCII art output
"""
from styles.fonts import FontManager
import config


def main():
    print("=" * 70)
    print("VCL Animation - Preview Demo")
    print("=" * 70)
    print()

    font_manager = FontManager(config.FONTS)

    print(f"Text: {config.TEXT}")
    print(f"Available fonts: {len(config.FONTS)}")
    print(f"Available effects: {len(config.ANIMATION_SEQUENCE)}")
    print()

    print("=" * 70)
    print("Font Samples")
    print("=" * 70)
    print()

    # Show first 5 fonts as examples
    for i, font in enumerate(config.FONTS[:5]):
        print(f"Font {i+1}: {font}")
        print("-" * 70)
        lines = font_manager.render_text(config.TEXT, font)
        for line in lines:
            print(line)
        print()

    print("=" * 70)
    print("Animation Effects (will cycle through these):")
    print("=" * 70)
    for i, effect in enumerate(config.ANIMATION_SEQUENCE, 1):
        print(f"{i}. {effect.replace('_', ' ').title()}")
    print()

    print("=" * 70)
    print("Ready to run!")
    print("=" * 70)
    print()
    print("To start the animation, run:")
    print("  python3 main.py")
    print()
    print("Controls:")
    print("  Q or ESC - Quit")
    print("  N - Next effect")
    print("  F - Next font")
    print()


if __name__ == "__main__":
    main()
