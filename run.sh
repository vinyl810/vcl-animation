#!/bin/bash
# VCL Animation Runner Script

echo "Starting VCL Animation..."
echo ""
echo "Make sure your terminal is at least 80x24 in size"
echo "for the best experience."
echo ""
echo "Controls:"
echo "  Q or ESC - Quit"
echo "  N - Next effect"
echo "  F - Next font"
echo ""

# Check if pyfiglet is installed
python3 -c "import pyfiglet" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Run the animation
python3 main.py
