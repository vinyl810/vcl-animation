"""Animation effects for VCL display"""
import math
import random
from typing import List, Callable
from styles.colors import color_manager


class AnimationEffect:
    """Base class for animation effects"""

    def __init__(self, duration: float):
        self.duration = duration
        self.elapsed = 0.0

    def update(self, dt: float) -> bool:
        """
        Update effect state

        Returns:
            True if effect should continue, False if done
        """
        self.elapsed += dt
        return self.elapsed < self.duration

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        """
        Get color function for rendering

        Args:
            lines: The text lines being rendered

        Returns:
            Function(line_idx, char_idx) -> curses color attribute
        """
        raise NotImplementedError

    def get_position_offset(self) -> tuple:
        """Get y_offset, x_offset for positioning"""
        return 0, 0

    def reset(self):
        """Reset effect to initial state"""
        self.elapsed = 0.0


class RainbowWaveEffect(AnimationEffect):
    """Rainbow color wave that flows across the text"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        max_width = max(len(line) for line in lines) if lines else 1
        time = self.elapsed

        def color_func(line_idx, char_idx):
            total_pos = line_idx * max_width + char_idx
            return color_manager.get_rainbow_color(total_pos, len(lines) * max_width, time)

        return color_func


class PulseEffect(AnimationEffect):
    """Pulsing brightness effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        # Sine wave pulse
        intensity = (math.sin(self.elapsed * 4) + 1) / 2  # 0 to 1

        def color_func(line_idx, char_idx):
            attr = color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)
            if intensity > 0.6:
                attr |= curses.A_BOLD
            return attr

        return color_func


class MatrixRainEffect(AnimationEffect):
    """Matrix-style falling characters with green color"""

    def __init__(self, duration: float, renderer):
        super().__init__(duration)
        self.renderer = renderer
        self.drops = []
        self._init_drops()

    def _init_drops(self):
        """Initialize rain drops"""
        height, width = self.renderer.get_dimensions()
        num_drops = width // 3

        for _ in range(num_drops):
            self.drops.append({
                'x': random.randint(0, width - 1),
                'y': random.randint(-height, 0),
                'speed': random.uniform(0.5, 2.0),
                'chars': [chr(random.randint(33, 126)) for _ in range(random.randint(5, 15))]
            })

    def update(self, dt: float) -> bool:
        """Update drop positions"""
        height, width = self.renderer.get_dimensions()

        for drop in self.drops:
            drop['y'] += drop['speed']

            # Reset drop if it goes off screen
            if drop['y'] > height:
                drop['y'] = random.randint(-height // 2, 0)
                drop['x'] = random.randint(0, width - 1)

        return super().update(dt)

    def render_background(self):
        """Render the matrix rain in background"""
        import curses

        for drop in self.drops:
            for i, char in enumerate(drop['chars']):
                y = int(drop['y']) + i
                x = drop['x']

                if 0 <= y < self.renderer.height and 0 <= x < self.renderer.width:
                    intensity = 1.0 - (i / len(drop['chars']))
                    attr = color_manager.get_matrix_color(intensity)
                    self.renderer.draw_text(y, x, char, attr)

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        def color_func(line_idx, char_idx):
            return color_manager.get_matrix_color(0.8)

        return color_func


class ColorWaveEffect(AnimationEffect):
    """Horizontal color wave"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        wave_offset = int(self.elapsed * 5) % 6

        def color_func(line_idx, char_idx):
            return color_manager.get_color_wave(char_idx, wave_offset)

        return color_func


class GlitchEffect(AnimationEffect):
    """Random glitch/corruption effect"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.glitch_chance = 0.1

    def get_position_offset(self) -> tuple:
        """Random position jitter"""
        if random.random() < self.glitch_chance:
            return random.randint(-2, 2), random.randint(-3, 3)
        return 0, 0

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses

        def color_func(line_idx, char_idx):
            if random.random() < self.glitch_chance:
                colors = [curses.COLOR_RED, curses.COLOR_GREEN, curses.COLOR_BLUE,
                         curses.COLOR_CYAN, curses.COLOR_MAGENTA]
                color = random.choice(colors)
                pair_id = color_manager.color_pairs.get(color, 0)
                return curses.color_pair(pair_id)
            return color_manager.get_rainbow_color(line_idx, len(lines), 0)

        return color_func


class ZoomEffect(AnimationEffect):
    """Zoom effect with pulsing size (no font change)"""

    def __init__(self, duration: float, font_manager):
        super().__init__(duration)
        self.font_manager = font_manager

    def update(self, dt: float) -> bool:
        result = super().update(dt)
        return result

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        def color_func(line_idx, char_idx):
            return color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)

        return color_func


class TypewriterEffect(AnimationEffect):
    """Typewriter effect - reveals text character by character"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.reveal_speed = 20  # characters per second

    def get_chars_visible(self, total_chars: int) -> int:
        """Calculate how many characters should be visible"""
        return min(int(self.elapsed * self.reveal_speed), total_chars)

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        total_chars = sum(len(line) for line in lines)
        chars_visible = self.get_chars_visible(total_chars)

        def color_func(line_idx, char_idx):
            # Calculate character position in total text
            char_pos = sum(len(lines[i]) for i in range(line_idx)) + char_idx

            if char_pos >= chars_visible:
                return -1  # Don't render this character yet

            return color_manager.get_rainbow_color(line_idx, len(lines), 0)

        return color_func


class ParticleExplosionEffect(AnimationEffect):
    """Particles explode outward from center"""

    def __init__(self, duration: float, renderer):
        super().__init__(duration)
        self.renderer = renderer
        self.particles = []
        self._init_particles()

    def _init_particles(self):
        """Initialize particles"""
        height, width = self.renderer.get_dimensions()
        center_y, center_x = height // 2, width // 2

        num_particles = 50
        for _ in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(5, 15)

            self.particles.append({
                'x': center_x,
                'y': center_y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'char': random.choice(['*', '.', '+', 'o', 'O', '@']),
                'life': random.uniform(0.5, 1.0)
            })

    def update(self, dt: float) -> bool:
        """Update particle positions"""
        for particle in self.particles:
            particle['x'] += particle['vx'] * dt
            particle['y'] += particle['vy'] * dt
            particle['life'] -= dt / self.duration

        return super().update(dt)

    def render_particles(self):
        """Render particles"""
        import curses

        for particle in self.particles:
            if particle['life'] > 0:
                y = int(particle['y'])
                x = int(particle['x'])

                if 0 <= y < self.renderer.height and 0 <= x < self.renderer.width:
                    intensity = particle['life']
                    attr = color_manager.get_rainbow_color(
                        int(particle['x']), self.renderer.width, self.elapsed
                    )
                    if intensity > 0.7:
                        attr |= curses.A_BOLD

                    self.renderer.draw_text(y, x, particle['char'], attr)

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        progress = self.elapsed / self.duration
        fade_in = min(1.0, progress * 3)  # Fade in during first third

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Use sequential reveal instead
            total_chars = sum(len(line) for line in lines)
            char_position = sum(len(lines[i]) for i in range(line_idx)) + char_idx
            reveal_threshold = fade_in * total_chars

            if char_position > reveal_threshold:
                return -1  # Don't render yet

            return color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)

        return color_func
