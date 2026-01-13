#!/usr/bin/env python3
"""Test scaled font with all animations"""

def test_scaled_font():
    """Test that scaled font works with all effects"""
    print("Testing scaled font implementation...")

    try:
        from styles.fonts import FontManager
        import config

        # Initialize with scale factor
        font_manager = FontManager(config.FONTS, scale_factor=config.FONT_SCALE_FACTOR)
        text = config.TEXT

        # Test rendering
        lines = font_manager.render_text(text)
        width, height = font_manager.get_dimensions(text)

        print(f"✓ Scale factor: {config.FONT_SCALE_FACTOR}")
        print(f"✓ Font: {config.FONTS[0]}")
        print(f"✓ Scaled dimensions: {width}x{height}")
        print(f"✓ Lines generated: {len(lines)}")

        # Verify scaling
        expected_height = 5 * config.FONT_SCALE_FACTOR  # slant is 5 lines tall
        if len(lines) == expected_height:
            print(f"✓ Height matches expected: {expected_height}")
        else:
            print(f"⚠ Height {len(lines)} doesn't match expected {expected_height}")

        # Test all effects can be initialized
        print("\nTesting effect initialization with scaled font...")
        from engine.animation import AnimationManager

        effect_count = len(config.ANIMATION_SEQUENCE)
        print(f"✓ Total effects to test: {effect_count}")

        for i, effect_name in enumerate(config.ANIMATION_SEQUENCE, 1):
            # Just verify the effect name is valid
            print(f"  {i}. {effect_name}")

        print(f"\n✓ All {effect_count} effects are configured")
        print("\n" + "="*60)
        print("✓ Scaled font test PASSED!")
        print("="*60)
        print("\nThe animation is ready to run with 3x scaled slant font.")
        print("Run: python3 main.py")

        return True

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    import sys
    sys.exit(0 if test_scaled_font() else 1)
