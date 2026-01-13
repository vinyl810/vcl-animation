#!/usr/bin/env python3
"""Improved VCL logo to ASCII art converter with edge detection"""
from PIL import Image, ImageFilter, ImageOps, ImageEnhance
import sys


def image_to_ascii_edge(image_path, width=150, height_scale=0.55):
    """
    Convert image to ASCII art with edge detection
    Better for logos with clear outlines
    """
    # Load image
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

    # Convert to grayscale
    img = img.convert('L')

    # Enhance contrast
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.0)

    # Apply edge detection
    edges = img.filter(ImageFilter.FIND_EDGES)

    # Invert so edges are white
    edges = ImageOps.invert(edges)

    # Increase contrast of edges
    enhancer = ImageEnhance.Contrast(edges)
    edges = enhancer.enhance(3.0)

    # Calculate new height to maintain aspect ratio
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * height_scale)

    # Resize image
    edges = edges.resize((width, new_height))

    # Convert pixels to ASCII with better characters for lines
    pixels = list(edges.getdata())
    ascii_art = []

    # Characters for different line directions and densities
    line_chars = {
        'empty': ' ',
        'light': '·',
        'medium': '▪',
        'heavy': '█',
        'h_line': '─',
        'v_line': '│',
        'diag1': '/',
        'diag2': '\\',
    }

    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        ascii_row = ''
        for j, pixel in enumerate(row):
            # Threshold-based character selection
            if pixel < 50:
                ascii_row += line_chars['heavy']
            elif pixel < 100:
                ascii_row += line_chars['medium']
            elif pixel < 150:
                ascii_row += line_chars['light']
            else:
                ascii_row += line_chars['empty']
        ascii_art.append(ascii_row)

    return ascii_art


def image_to_ascii_detailed(image_path, width=150, height_scale=0.55):
    """
    Convert image with detailed shading
    """
    # More detailed character set from dark to light
    ascii_chars = '█▓▒░▪·  '

    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

    # Convert to grayscale
    img = img.convert('L')

    # Enhance contrast
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.5)

    # Enhance sharpness
    enhancer = ImageEnhance.Sharpness(img)
    img = enhancer.enhance(2.0)

    # Calculate new height
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * height_scale)

    # Resize
    img = img.resize((width, new_height))

    # Convert to ASCII
    pixels = list(img.getdata())
    ascii_art = []

    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        ascii_row = ''
        for pixel in row:
            # Invert: dark pixels = dark characters
            char_index = int((pixel / 255) * (len(ascii_chars) - 1))
            char_index = len(ascii_chars) - 1 - char_index  # Invert
            ascii_row += ascii_chars[char_index]
        ascii_art.append(ascii_row)

    return ascii_art


def image_to_ascii_outline(image_path, width=150, height_scale=0.55):
    """
    Extract only the outline/edges
    """
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

    # Convert to grayscale
    img = img.convert('L')

    # Find edges
    edges = img.filter(ImageFilter.FIND_EDGES)

    # Enhance edges
    enhancer = ImageEnhance.Contrast(edges)
    edges = enhancer.enhance(3.0)

    # Threshold to binary
    edges = edges.point(lambda x: 0 if x < 128 else 255, '1')

    # Calculate new height
    aspect_ratio = img.height / img.width
    new_height = int(aspect_ratio * width * height_scale)

    # Resize
    edges = edges.resize((width, new_height))

    # Convert to ASCII
    pixels = list(edges.getdata())
    ascii_art = []

    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        ascii_row = ''
        for pixel in row:
            if pixel == 0:
                ascii_row += '█'
            else:
                ascii_row += ' '
        ascii_art.append(ascii_row)

    return ascii_art


def save_ascii_art(ascii_art, output_file):
    """Save ASCII art to file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        for line in ascii_art:
            f.write(line + '\n')


def main():
    image_path = '/mnt/c/Users/KimDaewon/Downloads/VCL_logo.webp'

    print("Converting VCL logo to high-quality ASCII art...")
    print("=" * 80)

    widths = [100, 120, 150]

    for width in widths:
        print(f"\n{'='*80}")
        print(f"Width: {width} characters")
        print(f"{'='*80}\n")

        # Edge detection version
        print("Method: Edge Detection")
        print("-" * 80)
        ascii_art = image_to_ascii_edge(image_path, width=width)
        if ascii_art:
            for line in ascii_art:
                print(line)
            if width == 120:
                save_ascii_art(ascii_art, 'vcl_logo_edge.txt')
                print(f"\nSaved to: vcl_logo_edge.txt")

        print("\n")

        # Detailed shading version
        print("Method: Detailed Shading")
        print("-" * 80)
        ascii_art = image_to_ascii_detailed(image_path, width=width)
        if ascii_art:
            for line in ascii_art:
                print(line)
            if width == 120:
                save_ascii_art(ascii_art, 'vcl_logo_shaded.txt')
                print(f"\nSaved to: vcl_logo_shaded.txt")

        print("\n")

        # Outline only version
        print("Method: Outline Only")
        print("-" * 80)
        ascii_art = image_to_ascii_outline(image_path, width=width)
        if ascii_art:
            for line in ascii_art:
                print(line)
            if width == 120:
                save_ascii_art(ascii_art, 'vcl_logo_outline.txt')
                print(f"\nSaved to: vcl_logo_outline.txt")

        if width < max(widths):
            input("\nPress Enter to continue to next size...")


if __name__ == "__main__":
    main()
