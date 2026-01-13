"""New animation effects with smooth transitions"""
import math
import random
from typing import List, Callable
from engine.effects import AnimationEffect
from styles.colors import color_manager


class WaveMotionEffect(AnimationEffect):
    """Wave motion - text moves up and down like a wave"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.wave_speed = 3.0
        self.wave_height = 2

    def get_position_offset(self) -> tuple:
        """Sine wave motion"""
        y_offset = int(math.sin(self.elapsed * self.wave_speed) * self.wave_height)
        return y_offset, 0

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        # Fade in at start, fade out at end
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            return color_manager.get_rainbow_color(
                line_idx + char_idx, len(lines) * 10, self.elapsed
            )
        return color_func

    def _get_fade_factor(self):
        """Calculate fade in/out factor"""
        progress = self.elapsed / self.duration
        if progress < 0.15:  # Fade in first 15%
            return progress / 0.15
        elif progress > 0.85:  # Fade out last 15%
            return (1.0 - progress) / 0.15
        return 1.0


class BounceEffect(AnimationEffect):
    """Bouncing effect - text bounces up and down"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.gravity = 20
        self.velocity = 0
        self.position = 0
        self.ground = 0
        self.damping = 0.7

    def update(self, dt: float) -> bool:
        """Update bounce physics"""
        self.velocity += self.gravity * dt
        self.position += self.velocity * dt

        # Bounce on ground
        if self.position >= self.ground:
            self.position = self.ground
            self.velocity = -self.velocity * self.damping

        return super().update(dt)

    def get_position_offset(self) -> tuple:
        return int(self.position), 0

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            return color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)
        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class FadeEffect(AnimationEffect):
    """Simple fade in and out effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        progress = self.elapsed / self.duration

        # Fade in first half, fade out second half
        if progress < 0.5:
            alpha = progress * 2
        else:
            alpha = (1.0 - progress) * 2

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Use alpha to control brightness instead
            attr = color_manager.get_rainbow_color(
                line_idx, len(lines), self.elapsed
            )
            # Only show bold when fully faded in
            if alpha > 0.8:
                attr |= curses.A_BOLD
            return attr
        return color_func


class ScanLineEffect(AnimationEffect):
    """Scan line effect - horizontal line scanning"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.scan_speed = 10

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        scan_position = (self.elapsed * self.scan_speed) % (len(lines) + 5)
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Highlight scan line
            distance = abs(line_idx - scan_position)
            if distance < 1:
                attr = color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)
                return attr | curses.A_BOLD
            elif distance < 2:
                return color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)
            else:
                return color_manager.get_rainbow_color(line_idx, len(lines), 0)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class NeonGlowEffect(AnimationEffect):
    """Neon glow pulsing effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        # Pulsing glow
        glow = (math.sin(self.elapsed * 8) + 1) / 2
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            attr = color_manager.get_rainbow_color(
                char_idx, len(lines[line_idx]) if line_idx < len(lines) else 10,
                self.elapsed
            )

            if glow > 0.7:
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


class FireEffect(AnimationEffect):
    """Fire/heat wave effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Fire colors: red -> yellow -> white
            heat = random.random() + (len(lines) - line_idx) / len(lines)

            if heat > 1.5:
                # White hot
                return curses.color_pair(0) | curses.A_BOLD
            elif heat > 1.0:
                # Yellow
                color_id = color_manager.color_pairs.get(curses.COLOR_YELLOW, 0)
                return curses.color_pair(color_id) | curses.A_BOLD
            else:
                # Red
                color_id = color_manager.color_pairs.get(curses.COLOR_RED, 0)
                return curses.color_pair(color_id)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class StarsEffect(AnimationEffect):
    """Twinkling stars effect"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.stars = []

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        import curses
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Random twinkling
            twinkle = random.random()
            base_color = color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)

            if twinkle > 0.95:
                return base_color | curses.A_BOLD
            elif twinkle > 0.90:
                return base_color
            else:
                # Dimmed
                return base_color

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class ShakeEffect(AnimationEffect):
    """Shake/earthquake effect"""

    def __init__(self, duration: float):
        super().__init__(duration)
        self.shake_intensity = 3

    def get_position_offset(self) -> tuple:
        """Random shaking"""
        # Shake more at the middle, less at start/end
        progress = self.elapsed / self.duration
        intensity_factor = 1.0 - abs(progress - 0.5) * 2

        y = int(random.uniform(-self.shake_intensity, self.shake_intensity) * intensity_factor)
        x = int(random.uniform(-self.shake_intensity * 2, self.shake_intensity * 2) * intensity_factor)
        return y, x

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            return color_manager.get_rainbow_color(line_idx, len(lines), self.elapsed)
        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class SpiralEffect(AnimationEffect):
    """Spiral color effect"""

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Removed random fade to prevent flickering
            # Spiral pattern
            angle = math.atan2(line_idx - len(lines)//2, char_idx - 10)
            distance = math.sqrt((line_idx - len(lines)//2)**2 + (char_idx - 10)**2)

            spiral_pos = (angle + distance + self.elapsed * 3) % (2 * math.pi)
            color_idx = int((spiral_pos / (2 * math.pi)) * 100)

            return color_manager.get_rainbow_color(color_idx, 100, 0)

        return color_func

    def _get_fade_factor(self):
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0


class DropEffect(AnimationEffect):
    """Rain drop effect"""

    def __init__(self, duration: float, renderer):
        super().__init__(duration)
        self.renderer = renderer
        self.drops = []
        self.gravity = 30  # Gravity acceleration
        self._init_drops()

    def _init_drops(self):
        """Initialize rain drops with varied sizes and shapes"""
        height, width = self.renderer.get_dimensions()
        # Increase number of particles for denser rain effect
        num_drops = min(120, int(width / 1.5))

        # Different particle types by size
        small_particles = ['·', '∙', '⋅', '°', '`', '.', ',', '\'']
        medium_particles = ['•', '▪', '▫', '▸', '▴', '▾', '◦', '○']
        large_particles = ['|', '¦', '‖', '!', '⁚', ':', ';']

        for i in range(num_drops):
            # Randomly choose size category (favor smaller particles)
            size_roll = random.random()
            if size_roll < 0.5:  # 50% small
                char = random.choice(small_particles)
                # Smaller particles have slower initial velocity and lower max velocity
                # Expanded by 10%: 2->1.8, 6->6.6, 15->13.5, 20->22
                velocity = random.uniform(1.8, 6.6)
                max_velocity = random.uniform(13.5, 22)
            elif size_roll < 0.85:  # 35% medium
                char = random.choice(medium_particles)
                # Expanded by 10%: 4->3.6, 8->8.8, 20->18, 28->30.8
                velocity = random.uniform(3.6, 8.8)
                max_velocity = random.uniform(18, 30.8)
            else:  # 15% large (but still not too big)
                char = random.choice(large_particles)
                # Expanded by 10%: 6->5.4, 12->13.2, 25->22.5, 35->38.5
                velocity = random.uniform(5.4, 13.2)
                max_velocity = random.uniform(22.5, 38.5)

            # Spread particles throughout the screen initially
            # Some start above screen, some start on screen for continuous effect
            y_range = height + height  # Total range: -height to +height
            start_y = -height + (i * y_range / num_drops) + random.uniform(-10, 10)

            self.drops.append({
                'x': random.randint(0, width - 1),
                'y': start_y,
                'velocity': velocity,  # Current velocity
                'max_velocity': max_velocity,  # Terminal velocity
                'char': char
            })

    def update(self, dt: float) -> bool:
        """Update drop positions with gravity acceleration"""
        height, width = self.renderer.get_dimensions()

        # Different particle types by size
        small_particles = ['·', '∙', '⋅', '°', '`', '.', ',', '\'']
        medium_particles = ['•', '▪', '▫', '▸', '▴', '▾', '◦', '○']
        large_particles = ['|', '¦', '‖', '!', '⁚', ':', ';']

        for drop in self.drops:
            # Apply gravity acceleration
            drop['velocity'] += self.gravity * dt

            # Limit to terminal velocity
            if drop['velocity'] > drop['max_velocity']:
                drop['velocity'] = drop['max_velocity']

            # Update position based on velocity
            drop['y'] += drop['velocity'] * dt

            if drop['y'] > height:
                # Respawn with new random properties
                # Vary the respawn height to prevent gaps
                drop['y'] = random.uniform(-height * 0.3, -1)
                drop['x'] = random.randint(0, width - 1)

                # Assign new size, velocity, and max velocity
                size_roll = random.random()
                if size_roll < 0.5:  # 50% small
                    drop['char'] = random.choice(small_particles)
                    drop['velocity'] = random.uniform(1.8, 6.6)
                    drop['max_velocity'] = random.uniform(13.5, 22)
                elif size_roll < 0.85:  # 35% medium
                    drop['char'] = random.choice(medium_particles)
                    drop['velocity'] = random.uniform(3.6, 8.8)
                    drop['max_velocity'] = random.uniform(18, 30.8)
                else:  # 15% large
                    drop['char'] = random.choice(large_particles)
                    drop['velocity'] = random.uniform(5.4, 13.2)
                    drop['max_velocity'] = random.uniform(22.5, 38.5)

        # Update elapsed time
        self.elapsed += dt

        # If duration is very large (>10000), treat as infinite loop
        # Keep running indefinitely
        if self.duration > 10000:
            return True

        # Otherwise, check if we should continue
        return self.elapsed < self.duration

    def render_background(self):
        """Render rain drops with Synthwave colors"""
        import curses

        for drop in self.drops:
            y = int(drop['y'])
            x = drop['x']

            if 0 <= y < self.renderer.height and 0 <= x < self.renderer.width:
                # Use Synthwave color palette for particles
                attr = color_manager.get_synthwave_color(x, self.renderer.width, self.elapsed)
                self.renderer.draw_text(y, x, drop['char'], attr)

    def get_color_func(self, lines: List[str]) -> Callable[[int, int], int]:
        fade = self._get_fade_factor()

        def color_func(line_idx, char_idx):
            # Use Synthwave color palette for VCL text
            return color_manager.get_synthwave_color(line_idx + char_idx, len(lines) * 10, self.elapsed)
        return color_func

    def _get_fade_factor(self):
        # For infinite mode (duration > 10000), skip fade out
        if self.duration > 10000:
            progress = min(self.elapsed / 5.0, 1.0)  # Fade in over 5 seconds, then stay
            return progress

        # Normal mode with fade in/out
        progress = self.elapsed / self.duration
        if progress < 0.15:
            return progress / 0.15
        elif progress > 0.85:
            return (1.0 - progress) / 0.15
        return 1.0
