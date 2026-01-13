"""Smooth animation effects without shaking or flickering"""
import math
import random
from typing import List, Callable
from engine.effects import AnimationEffect
from styles.colors import color_manager


class GradientShiftEffect(AnimationEffect):
    """Smooth gradient color shift"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Smooth gradient that shifts over time
            position = (line_idx + char_idx + self.elapsed * 10) % 100
            return color_manager.get_rainbow_color(int(position), 100, 0)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class RotateColorsEffect(AnimationEffect):
    """Smooth color rotation around the text"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Color rotates based on angle from center
            center_y = len(lines) / 2
            center_x = 30  # Approximate center

            angle = math.atan2(line_idx - center_y, char_idx - center_x)
            rotation = (angle + self.elapsed * 2) % (2 * math.pi)
            color_idx = int((rotation / (2 * math.pi)) * 100)

            return color_manager.get_rainbow_color(color_idx, 100, 0)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class SlideEffect(AnimationEffect):
    """Smooth slide in from side"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.max_offset = 50

    def get_position_offset(self) -> tuple:
        """Smooth slide from right to left"""
        progress = self.elapsed / self.duration

        # Ease in-out
        if progress < 0.2:
            t = progress / 0.2
            offset = self.max_offset * (1 - t * t)
        elif progress > 0.8:
            t = (progress - 0.8) / 0.2
            offset = -self.max_offset * (t * t)
        else:
            offset = 0

        return 0, int(offset)

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            return color_manager.get_rainbow_color(
                line_idx + char_idx, len(lines) * 10, self.elapsed
            )
        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class AuroraEffect(AnimationEffect):
    """Smooth aurora/northern lights effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Smooth wave pattern like aurora
            wave1 = math.sin(char_idx * 0.2 + self.elapsed * 2)
            wave2 = math.sin(char_idx * 0.15 + line_idx * 0.3 + self.elapsed * 1.5)
            wave_value = (wave1 + wave2) / 2

            # Map to green/blue colors (aurora colors)
            if wave_value > 0.5:
                color_id = color_manager.color_pairs.get(curses.COLOR_CYAN, 0)
            elif wave_value > 0:
                color_id = color_manager.color_pairs.get(curses.COLOR_GREEN, 0)
            elif wave_value > -0.5:
                color_id = color_manager.color_pairs.get(curses.COLOR_BLUE, 0)
            else:
                color_id = color_manager.color_pairs.get(curses.COLOR_MAGENTA, 0)

            attr = curses.color_pair(color_id if color_id else 0)
            if wave_value > 0.7:
                attr |= curses.A_BOLD

            return attr

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class FlowEffect(AnimationEffect):
    """Smooth flowing color effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Diagonal flow
            flow_position = (line_idx * 2 + char_idx - self.elapsed * 15) % 100
            return color_manager.get_rainbow_color(int(flow_position), 100, 0)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class ShimmerEffect(AnimationEffect):
    """Gentle shimmer effect (smooth, not twinkling)"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Smooth shimmer using sine wave
            shimmer = (math.sin(self.elapsed * 3 + line_idx + char_idx * 0.5) + 1) / 2

            base_color = color_manager.get_rainbow_color(
                line_idx + char_idx, len(lines) * 10, self.elapsed
            )

            # Only add bold when shimmer is high, creating smooth brightness changes
            if shimmer > 0.8:
                return base_color | curses.A_BOLD
            else:
                return base_color

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0
