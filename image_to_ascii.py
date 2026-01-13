#!/usr/bin/env python3
"""Convert VCL logo image to ASCII art"""
from PIL import Image
import sys


def image_to_ascii(image_path, width=100, height_scale=0.55):
    """
    Convert image to ASCII art

    Args:
        image_path: Path to image file
        width: Width of ASCII art in characters
        height_scale: Scale factor for height (terminal characters are taller than wide)
    """
    # ASCII characters from darkest to lightest
    # More detailed character set for better representation
    ascii_chars = '@%#*+=-:. '

    # Load image
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

    # Convert to grayscale
    img = img.convert('L')

    # Calculate new height to maintain aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * height_scale)

    # Resize image
    img = img.resize((width, new_height))

    # Convert pixels to ASCII
    pixels = list(img.getdata())
    ascii_art = []

    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        ascii_row = ''
        for pixel in row:
            # Map pixel value (0-255) to ASCII character
            char_index = int((pixel / 255) * (len(ascii_chars) - 1))
            ascii_row += ascii_chars[char_index]
        ascii_art.append(ascii_row)

    return ascii_art


def image_to_ascii_binary(image_path, width=100, height_scale=0.55, threshold=128):
    """
    Convert image to binary ASCII art (only █ and space)
    Better for logos with clear black/white separation
    """
    # Load image
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

    # Convert to grayscale
    img = img.convert('L')

    # Calculate new height to maintain aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * height_scale)

    # Resize image
    img = img.resize((width, new_height))

    # Convert pixels to binary ASCII
    pixels = list(img.getdata())
    ascii_art = []

    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        ascii_row = ''
        for pixel in row:
            # Binary threshold
            if pixel < threshold:
                ascii_row += '█'  # Block for dark pixels
            else:
                ascii_row += ' '  # Space for light pixels
        ascii_art.append(ascii_row)

    return ascii_art


def save_ascii_art(ascii_art, output_file):
    """Save ASCII art to file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in ascii_art:
            f.write(line + '\n')


def main():
    image_path = '/mnt/c/Users/KimDaewon/Downloads/VCL_logo.webp'

    print("Converting VCL logo to ASCII art...")
    print("=" * 80)

    # Try different widths and styles
    widths = [60, 80, 100, 120]

    for width in widths:
        print(f"\n{'='*80}")
        print(f"Width: {width} characters")
        print(f"{'='*80}\n")

        # Detailed ASCII (grayscale)
        print("Style: Detailed (grayscale)")
        print("-" * 80)
        ascii_art_detailed = image_to_ascii(image_path, width=width)
        if ascii_art_detailed:
            for line in ascii_art_detailed:
                print(line)
            # Save the 80-width version
            if width == 80:
                save_ascii_art(ascii_art_detailed, 'vcl_logo_detailed.txt')
                print(f"\nSaved to: vcl_logo_detailed.txt")

        print("\n")

        # Binary ASCII (block style)
        print("Style: Binary (block)")
        print("-" * 80)
        ascii_art_binary = image_to_ascii_binary(image_path, width=width, threshold=200)
        if ascii_art_binary:
            for line in ascii_art_binary:
                print(line)
            # Save the 80-width version
            if width == 80:
                save_ascii_art(ascii_art_binary, 'vcl_logo_binary.txt')
                print(f"\nSaved to: vcl_logo_binary.txt")

        print("\n")


if __name__ == "__main__":
    main()
