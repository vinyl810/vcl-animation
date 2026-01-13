"""Animation sequence manager"""
import time
from typing import List
from engine.effects import (
    AnimationEffect, RainbowWaveEffect, PulseEffect, MatrixRainEffect,
    ColorWaveEffect, GlitchEffect, ZoomEffect, TypewriterEffect,
    ParticleExplosionEffect
)
from engine.new_effects import (
    WaveMotionEffect, BounceEffect, FadeEffect, ScanLineEffect,
    NeonGlowEffect, FireEffect, StarsEffect, ShakeEffect,
    SpiralEffect, DropEffect
)
from engine.smooth_effects import (
    GradientShiftEffect, RotateColorsEffect, SlideEffect,
    AuroraEffect, FlowEffect, ShimmerEffect
)
from engine.renderer import Renderer
from styles.fonts import FontManager
from styles.colors import color_manager


class AnimationManager:
    """Manages animation sequence and transitions"""

    def __init__(self, renderer: Renderer, font_manager: FontManager,
                 text: str, sequence: List[str], duration_per_effect: float):
        self.renderer = renderer
        self.font_manager = font_manager
        self.text = text
        self.sequence = sequence
        self.duration_per_effect = duration_per_effect

        self.current_effect_idx = 0
        self.current_effect = None
        self.running = True

        self._init_next_effect()

    def _create_effect(self, effect_name: str) -> AnimationEffect:
        """Create an effect instance by name"""
        effects_map = {
            # Original effects
            'rainbow_wave': lambda: RainbowWaveEffect(self.duration_per_effect),
            'pulse': lambda: PulseEffect(self.duration_per_effect),
            'matrix_rain': lambda: MatrixRainEffect(self.duration_per_effect, self.renderer),
            'color_wave': lambda: ColorWaveEffect(self.duration_per_effect),
            'glitch': lambda: GlitchEffect(self.duration_per_effect),
            'zoom': lambda: ZoomEffect(self.duration_per_effect, self.font_manager),
            'typewriter': lambda: TypewriterEffect(self.duration_per_effect),
            'particle_explosion': lambda: ParticleExplosionEffect(self.duration_per_effect, self.renderer),
            # New effects
            'wave_motion': lambda: WaveMotionEffect(self.duration_per_effect),
            'bounce': lambda: BounceEffect(self.duration_per_effect),
            'fade': lambda: FadeEffect(self.duration_per_effect),
            'scan_line': lambda: ScanLineEffect(self.duration_per_effect),
            'neon_glow': lambda: NeonGlowEffect(self.duration_per_effect),
            'fire': lambda: FireEffect(self.duration_per_effect),
            'stars': lambda: StarsEffect(self.duration_per_effect),
            'shake': lambda: ShakeEffect(self.duration_per_effect),
            'spiral': lambda: SpiralEffect(self.duration_per_effect),
            'drop': lambda: DropEffect(self.duration_per_effect, self.renderer),
            # Smooth effects (no shaking or flickering)
            'gradient_shift': lambda: GradientShiftEffect(self.duration_per_effect),
            'rotate_colors': lambda: RotateColorsEffect(self.duration_per_effect),
            'slide': lambda: SlideEffect(self.duration_per_effect),
            'aurora': lambda: AuroraEffect(self.duration_per_effect),
            'flow': lambda: FlowEffect(self.duration_per_effect),
            'shimmer': lambda: ShimmerEffect(self.duration_per_effect),
        }

        if effect_name in effects_map:
            return effects_map[effect_name]()
        else:
            return RainbowWaveEffect(self.duration_per_effect)

    def _init_next_effect(self):
        """Initialize the next effect in sequence"""
        if self.current_effect_idx >= len(self.sequence):
            # Loop back to start
            self.current_effect_idx = 0
            self.font_manager.current_font_idx = 0  # Reset font

        effect_name = self.sequence[self.current_effect_idx]
        self.current_effect = self._create_effect(effect_name)

    def update(self, dt: float):
        """Update current animation effect"""
        if not self.current_effect:
            return

        # Update effect
        should_continue = self.current_effect.update(dt)

        if not should_continue:
            # Move to next effect
            self.current_effect_idx += 1
            self._init_next_effect()

    def render(self):
        """Render current animation frame"""
        if not self.current_effect:
            return

        # Clear screen
        self.renderer.clear()

        # Handle special effects with custom rendering
        if isinstance(self.current_effect, MatrixRainEffect):
            self.current_effect.render_background()
        elif isinstance(self.current_effect, ParticleExplosionEffect):
            self.current_effect.render_particles()
        elif isinstance(self.current_effect, DropEffect):
            self.current_effect.render_background()

        # Get ASCII art for current font
        lines = self.font_manager.render_text(self.text)

        # Get position offset from effect
        y_offset, x_offset = self.current_effect.get_position_offset()

        # Get color function from effect
        color_func = self.current_effect.get_color_func(lines)

        # Render ASCII art with effect
        self.renderer.draw_ascii_art(
            lines,
            y_offset=y_offset,
            x_offset=x_offset,
            color_func=color_func,
            center=True
        )

        # Refresh screen
        self.renderer.refresh()

    def handle_input(self):
        """Handle user input"""
        key = self.renderer.get_key()

        if key == ord('q') or key == ord('Q') or key == 27:  # q or ESC
            self.running = False
        elif key == ord('n') or key == ord('N'):  # Next effect
            self.current_effect_idx += 1
            self._init_next_effect()
        elif key == ord('f') or key == ord('F'):  # Next font
            self.font_manager.next_font()

    def is_running(self) -> bool:
        """Check if animation should continue"""
        return self.running
