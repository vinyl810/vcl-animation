#!/usr/bin/env python3
"""Fix flickering by removing random fade logic"""
import re

files_to_fix = [
    'engine/effects.py',
    'engine/new_effects.py',
    'engine/smooth_effects.py'
]

for filepath in files_to_fix:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace random.random() > fade with position-based pattern
    # Pattern: if random.random() > fade:
    #          return -1
    # Replace with: pass (remove the check entirely for now)

    # Find and replace the pattern
    original_content = content

    # Pattern 1: Simple fade check with return -1
    pattern1 = r'if random\.random\(\) > fade:\s*\n\s*return -1\s*\n'
    replacement1 = '# Removed random fade to prevent flickering\n'
    content = re.sub(pattern1, replacement1, content)

    # Pattern 2: fade_in variant
    pattern2 = r'if random\.random\(\) > fade_in:\s*\n\s*return -1\s*\n'
    content = re.sub(pattern2, replacement1, content)

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print(f"No changes: {filepath}")

print("\nDone! Flickering should be fixed.")
