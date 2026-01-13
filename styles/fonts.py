"""ASCII art font management using pyfiglet"""
import pyfiglet
from typing import List, Tuple
from styles.vcl_logo import get_vcl_logo


class FontManager:
    """Manages ASCII art fonts and text rendering"""

    def __init__(self, available_fonts: List[str], scale_factor: int = 1):
        self.available_fonts = available_fonts
        self.current_font_idx = 0
        self.cache = {}
        self.vcl_logo_style = 'hq'  # Can be 'hq' (high quality) or 'simple'
        self.scale_factor = scale_factor  # Scaling factor for enlarging fonts

    def render_text(self, text: str, font: str = None) -> List[str]:
        """Render text as ASCII art"""
        if font is None:
            font = self.available_fonts[self.current_font_idx]

        # Check if this is the custom VCL logo
        if font == 'vcl_logo' and text.upper() == 'VCL':
            return get_vcl_logo(self.vcl_logo_style)

        # Check cache
        cache_key = f"{text}:{font}:{self.scale_factor}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        try:
            fig = pyfiglet.Figlet(font=font)
            result = fig.renderText(text)
            lines = result.split('\n')

            # Remove trailing empty lines
            while lines and not lines[-1].strip():
                lines.pop()

            # Apply scaling if needed
            if self.scale_factor > 1:
                lines = self._scale_ascii_art(lines, self.scale_factor)

            self.cache[cache_key] = lines
            return lines

        except pyfiglet.FontNotFound:
            # Fallback to standard font
            fig = pyfiglet.Figlet(font='standard')
            result = fig.renderText(text)
            lines = result.split('\n')

            while lines and not lines[-1].strip():
                lines.pop()

            # Apply scaling if needed
            if self.scale_factor > 1:
                lines = self._scale_ascii_art(lines, self.scale_factor)

            return lines

    def _scale_ascii_art(self, lines: List[str], scale: int) -> List[str]:
        """Scale ASCII art by given factor"""
        if scale <= 1:
            return lines

        scaled_lines = []

        for line in lines:
            # Scale horizontally: repeat each character
            scaled_line = ''.join(char * scale for char in line)

            # Scale vertically: repeat each line
            for _ in range(scale):
                scaled_lines.append(scaled_line)

        return scaled_lines

    def get_dimensions(self, text: str, font: str = None) -> Tuple[int, int]:
        """Get width and height of rendered text"""
        lines = self.render_text(text, font)
        if not lines:
            return 0, 0

        height = len(lines)
        width = max(len(line) for line in lines) if lines else 0
        return width, height

    def next_font(self):
        """Switch to next font"""
        self.current_font_idx = (self.current_font_idx + 1) % len(self.available_fonts)

    def get_current_font(self) -> str:
        """Get current font name"""
        return self.available_fonts[self.current_font_idx]

    def clear_cache(self):
        """Clear the render cache"""
        self.cache.clear()
