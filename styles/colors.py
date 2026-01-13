"""Color management for terminal animations"""
import curses
import math


class ColorManager:
    """Manages color pairs and color effects"""

    def __init__(self):
        self.initialized = False
        self.color_pairs = {}
        self.pair_counter = 1

    def init_colors(self):
        """Initialize color support"""
        if not curses.has_colors():
            return False

        curses.start_color()
        curses.use_default_colors()

        # Initialize basic color pairs
        self._init_basic_pairs()

        # Initialize gradient pairs if terminal supports extended colors
        if curses.COLORS >= 256:
            self._init_extended_pairs()

        self.initialized = True
        return True

    def _init_basic_pairs(self):
        """Initialize basic 8-color pairs"""
        colors = [
            curses.COLOR_RED,
            curses.COLOR_GREEN,
            curses.COLOR_YELLOW,
            curses.COLOR_BLUE,
            curses.COLOR_MAGENTA,
            curses.COLOR_CYAN,
            curses.COLOR_WHITE
        ]

        for color in colors:
            pair_id = self.pair_counter
            curses.init_pair(pair_id, color, -1)
            self.color_pairs[color] = pair_id
            self.pair_counter += 1

    def _init_extended_pairs(self):
        """Initialize 256-color pairs for smooth gradients"""
        # Rainbow gradient colors
        rainbow_colors = [196, 202, 208, 214, 220, 226, 190, 154, 118, 82, 46, 47, 48, 49, 50, 51, 45, 39, 33, 27, 21, 57, 93, 129, 165, 201]

        for color in rainbow_colors:
            if self.pair_counter < curses.COLOR_PAIRS:
                curses.init_pair(self.pair_counter, color, -1)
                self.color_pairs[f'rainbow_{color}'] = self.pair_counter
                self.pair_counter += 1

        # Matrix green variations
        matrix_greens = [22, 28, 34, 40, 46, 82, 118, 154, 190, 226]
        for color in matrix_greens:
            if self.pair_counter < curses.COLOR_PAIRS:
                curses.init_pair(self.pair_counter, color, -1)
                self.color_pairs[f'matrix_{color}'] = self.pair_counter
                self.pair_counter += 1

        # Synthwave/Cyberpunk gradient: Pink -> Purple -> Cyan -> Blue
        synthwave_colors = [
            197, 198, 199, 200, 201,  # Neon Pink
            165, 129, 93, 99, 105,     # Purple gradient
            141, 147, 153, 159,         # Light Purple to Cyan
            123, 87, 51, 45, 39,        # Cyan to Blue
            33, 27, 21, 57              # Deep Blue
        ]
        for color in synthwave_colors:
            if self.pair_counter < curses.COLOR_PAIRS:
                curses.init_pair(self.pair_counter, color, -1)
                self.color_pairs[f'synthwave_{color}'] = self.pair_counter
                self.pair_counter += 1

    def get_rainbow_color(self, position, total_positions, time=0):
        """Get rainbow gradient color based on position"""
        if not self.initialized or curses.COLORS < 256:
            # Fallback to basic colors
            basic_colors = [
                curses.COLOR_RED, curses.COLOR_YELLOW, curses.COLOR_GREEN,
                curses.COLOR_CYAN, curses.COLOR_BLUE, curses.COLOR_MAGENTA
            ]
            idx = int((position / total_positions) * len(basic_colors)) % len(basic_colors)
            return curses.color_pair(self.color_pairs.get(basic_colors[idx], 0))

        # Use extended colors for smooth rainbow
        rainbow_keys = [k for k in self.color_pairs.keys() if isinstance(k, str) and k.startswith('rainbow_')]
        if not rainbow_keys:
            return curses.color_pair(0)

        # Add time-based animation
        animated_pos = (position + time * 10) % total_positions
        idx = int((animated_pos / total_positions) * len(rainbow_keys))
        idx = idx % len(rainbow_keys)

        return curses.color_pair(self.color_pairs[rainbow_keys[idx]])

    def get_matrix_color(self, intensity):
        """Get matrix green color based on intensity (0.0 to 1.0)"""
        if not self.initialized:
            return curses.color_pair(0)

        if curses.COLORS < 256:
            return curses.color_pair(self.color_pairs.get(curses.COLOR_GREEN, 0))

        matrix_keys = sorted([k for k in self.color_pairs.keys() if isinstance(k, str) and k.startswith('matrix_')])
        if not matrix_keys:
            return curses.color_pair(self.color_pairs.get(curses.COLOR_GREEN, 0))

        idx = int(intensity * (len(matrix_keys) - 1))
        idx = max(0, min(idx, len(matrix_keys) - 1))

        return curses.color_pair(self.color_pairs[matrix_keys[idx]])

    def get_pulse_color(self, base_color, intensity):
        """Get pulsing color effect"""
        if not self.initialized:
            return curses.color_pair(0)

        # For now, return base color with brightness attribute
        color_id = self.color_pairs.get(base_color, 0)
        attr = curses.color_pair(color_id)

        if intensity > 0.7:
            attr |= curses.A_BOLD

        return attr

    def get_color_wave(self, position, wave_offset):
        """Get color wave effect"""
        colors = [
            curses.COLOR_RED,
            curses.COLOR_YELLOW,
            curses.COLOR_GREEN,
            curses.COLOR_CYAN,
            curses.COLOR_BLUE,
            curses.COLOR_MAGENTA
        ]

        idx = (position + wave_offset) % len(colors)
        color_id = self.color_pairs.get(colors[idx], 0)
        return curses.color_pair(color_id)

    def get_synthwave_color(self, position, total_positions, time=0):
        """Get Synthwave/Cyberpunk gradient color based on position"""
        if not self.initialized or curses.COLORS < 256:
            # Fallback to basic colors (pink, purple, cyan, blue)
            basic_colors = [
                curses.COLOR_MAGENTA, curses.COLOR_MAGENTA,
                curses.COLOR_BLUE, curses.COLOR_CYAN
            ]
            idx = int((position / total_positions) * len(basic_colors)) % len(basic_colors)
            return curses.color_pair(self.color_pairs.get(basic_colors[idx], 0))

        # Use extended colors for smooth synthwave gradient
        synthwave_keys = sorted([k for k in self.color_pairs.keys() if isinstance(k, str) and k.startswith('synthwave_')])
        if not synthwave_keys:
            return curses.color_pair(0)

        # Add time-based animation (slower and reversed)
        animated_pos = (position - time * 3) % total_positions
        idx = int((animated_pos / total_positions) * len(synthwave_keys))
        idx = idx % len(synthwave_keys)

        return curses.color_pair(self.color_pairs[synthwave_keys[idx]])


# Global color manager instance
color_manager = ColorManager()
