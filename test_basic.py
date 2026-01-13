#!/usr/bin/env python3
"""
Basic functionality test for VCL Animation
Tests imports and ASCII art generation without running the full curses app
"""

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        import config
        from engine.renderer import Renderer
        from engine.animation import AnimationManager
        from engine.effects import (
            RainbowWaveEffect, PulseEffect, MatrixRainEffect,
            ColorWaveEffect, GlitchEffect, ZoomEffect,
            TypewriterEffect, ParticleExplosionEffect
        )
        from styles.fonts import FontManager
        from styles.colors import color_manager
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False


def test_font_manager():
    """Test font manager and ASCII art generation"""
    print("\nTesting font manager...")
    try:
        from styles.fonts import FontManager
        import config

        font_manager = FontManager(config.FONTS, scale_factor=config.FONT_SCALE_FACTOR)
        text = config.TEXT

        # Test rendering with default font
        lines = font_manager.render_text(text)
        print(f"✓ Generated ASCII art with {len(lines)} lines")

        # Print the ASCII art
        print("\nGenerated ASCII art:")
        print("-" * 60)
        for line in lines:
            print(line)
        print("-" * 60)

        # Test dimensions
        width, height = font_manager.get_dimensions(text)
        print(f"✓ Dimensions: {width}x{height}")

        # Test font switching
        font_manager.next_font()
        new_font = font_manager.get_current_font()
        print(f"✓ Switched to font: {new_font}")

        return True
    except Exception as e:
        print(f"✗ Font manager error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_config():
    """Test configuration"""
    print("\nTesting configuration...")
    try:
        import config

        print(f"✓ Text: {config.TEXT}")
        print(f"✓ FPS: {config.FPS}")
        print(f"✓ Duration per style: {config.DURATION_PER_STYLE}s")
        print(f"✓ Number of fonts: {len(config.FONTS)}")
        print(f"✓ Number of effects: {len(config.ANIMATION_SEQUENCE)}")
        print(f"✓ Effects: {', '.join(config.ANIMATION_SEQUENCE)}")

        return True
    except Exception as e:
        print(f"✗ Config error: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("VCL Animation - Basic Functionality Test")
    print("=" * 60)

    results = []

    results.append(("Imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("Font Manager", test_font_manager()))

    print("\n" + "=" * 60)
    print("Test Results:")
    print("=" * 60)

    all_passed = True
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        symbol = "✓" if result else "✗"
        print(f"{symbol} {test_name}: {status}")
        if not result:
            all_passed = False

    print("=" * 60)

    if all_passed:
        print("\n✓ All tests passed!")
        print("\nYou can now run the animation with:")
        print("  python main.py")
        print("or")
        print("  ./run.sh")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")

    return 0 if all_passed else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
