#!/bin/bash
# VCL Animation Installation Script
# This script helps you install vcl-animation as a system command

echo "VCL Animation Installation"
echo "=========================="
echo ""
echo "Choose installation method:"
echo "  1) Add alias to ~/.bashrc (Recommended, easy to uninstall)"
echo "  2) Create symlink in ~/bin (Requires ~/bin in PATH)"
echo "  3) Install to /usr/local/bin (Requires sudo, system-wide)"
echo "  4) Show manual installation instructions"
echo ""
read -p "Enter choice [1-4]: " choice

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MAIN_SCRIPT="$SCRIPT_DIR/main.py"

case $choice in
    1)
        echo ""
        echo "Adding alias to ~/.bashrc..."

        # Check if alias already exists
        if grep -q "alias vcl-animation=" ~/.bashrc; then
            echo "Alias already exists in ~/.bashrc!"
            read -p "Update it? [y/n]: " update
            if [ "$update" = "y" ]; then
                # Remove old alias
                sed -i '/alias vcl-animation=/d' ~/.bashrc
            else
                echo "Installation cancelled."
                exit 0
            fi
        fi

        # Add alias
        echo "" >> ~/.bashrc
        echo "# VCL Animation" >> ~/.bashrc
        echo "alias vcl-animation='cd \"$SCRIPT_DIR\" && python3 main.py'" >> ~/.bashrc

        echo ""
        echo "✓ Installation complete!"
        echo ""
        echo "Run the following command to reload your shell:"
        echo "  source ~/.bashrc"
        echo ""
        echo "Then you can run the animation anywhere with:"
        echo "  vcl-animation"
        echo ""
        echo "To uninstall, remove the alias from ~/.bashrc"
        ;;

    2)
        echo ""
        echo "Creating symlink in ~/bin..."

        # Create ~/bin if it doesn't exist
        mkdir -p ~/bin

        # Create wrapper script
        cat > ~/bin/vcl-animation << EOF
#!/bin/bash
cd "$SCRIPT_DIR"
python3 main.py "\$@"
EOF

        chmod +x ~/bin/vcl-animation

        echo ""
        echo "✓ Installation complete!"
        echo ""

        # Check if ~/bin is in PATH
        if [[ ":$PATH:" == *":$HOME/bin:"* ]]; then
            echo "You can now run the animation with:"
            echo "  vcl-animation"
        else
            echo "Add ~/bin to your PATH by adding this to ~/.bashrc:"
            echo "  export PATH=\"\$HOME/bin:\$PATH\""
            echo ""
            echo "Then reload your shell:"
            echo "  source ~/.bashrc"
            echo ""
            echo "After that, you can run:"
            echo "  vcl-animation"
        fi

        echo ""
        echo "To uninstall:"
        echo "  rm ~/bin/vcl-animation"
        ;;

    3)
        echo ""
        echo "Installing to /usr/local/bin (requires sudo)..."

        # Create wrapper script
        sudo tee /usr/local/bin/vcl-animation > /dev/null << EOF
#!/bin/bash
cd "$SCRIPT_DIR"
python3 main.py "\$@"
EOF

        sudo chmod +x /usr/local/bin/vcl-animation

        echo ""
        echo "✓ Installation complete!"
        echo ""
        echo "You can now run the animation from anywhere with:"
        echo "  vcl-animation"
        echo ""
        echo "To uninstall:"
        echo "  sudo rm /usr/local/bin/vcl-animation"
        ;;

    4)
        echo ""
        echo "Manual Installation Instructions"
        echo "================================"
        echo ""
        echo "Method A: Using alias (Recommended)"
        echo "-----------------------------------"
        echo "Add this line to your ~/.bashrc:"
        echo "  alias vcl-animation='cd \"$SCRIPT_DIR\" && python3 main.py'"
        echo ""
        echo "Then reload:"
        echo "  source ~/.bashrc"
        echo ""
        echo ""
        echo "Method B: Using symlink"
        echo "----------------------"
        echo "1. Create the script:"
        echo "  echo '#!/bin/bash' > ~/bin/vcl-animation"
        echo "  echo 'cd \"$SCRIPT_DIR\"' >> ~/bin/vcl-animation"
        echo "  echo 'python3 main.py \"\$@\"' >> ~/bin/vcl-animation"
        echo "  chmod +x ~/bin/vcl-animation"
        echo ""
        echo "2. Make sure ~/bin is in your PATH"
        echo ""
        echo ""
        echo "Method C: Direct execution"
        echo "-------------------------"
        echo "You can always run directly:"
        echo "  cd $SCRIPT_DIR"
        echo "  python3 main.py"
        echo ""
        ;;

    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac
