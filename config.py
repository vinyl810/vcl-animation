"""Configuration for VCL Animation"""
import json
import os

# Default config file path
DEFAULT_CONFIG_FILE = "configs/default.json"

def load_config(config_file=None):
    """Load configuration from JSON file"""
    if config_file is None:
        config_file = DEFAULT_CONFIG_FILE

    config_path = os.path.join(os.path.dirname(__file__), config_file)

    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: Config file '{config_file}' not found. Using fallback defaults.")
        return None

# Load configuration from JSON
_config = load_config()

# Performance settings
FPS = _config.get('fps', 30) if _config else 30
FRAME_DELAY = 1.0 / FPS

# Animation settings
TEXT = _config.get('text', 'VCL') if _config else 'VCL'
DURATION_PER_STYLE = _config.get('duration_per_effect', 5.0) if _config else 5.0

# Color settings
COLOR_ENABLED = True

# Available fonts (will cycle through these)
# Using alpha - largest clean slant-style font
FONTS = _config.get('fonts', ['alpha']) if _config else ['alpha']

# Font scaling factor (1 = normal, 2 = 2x larger, 3 = 3x larger)
FONT_SCALE_FACTOR = _config.get('font_scale_factor', 1) if _config else 1

# Alternative fonts (uncomment to enable font cycling with F key):
# FONTS = [
#     'slant',          # Clean and modern diagonal style
#     'doom',           # Rounded and cute style
#     'starwars',       # Classic retro style
#     'big',            # Large and bold
#     'speed',          # Fast-looking slanted
#     'lean',           # Minimalist underscores
#     'graffiti',       # Street art style
#     'larry3d',        # 3D effect with shadows
#     'ogre',           # Small and compact
#     'small',          # Tiny and minimal
#     'smslant',        # Small slanted
#     'isometric1',     # 3D isometric view
#     'colossal',       # Massive number style
#     'univers',        # Elegant curved style
#     'cyberlarge'      # Cyber/tech style
# ]

# Animation sequence (will play in order)
# All effects have smooth fade in/out transitions
# Loaded from JSON config file
ANIMATION_SEQUENCE = _config.get('animation_sequence', ['drop']) if _config else ['drop']
