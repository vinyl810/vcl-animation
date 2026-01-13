#!/usr/bin/env python3
"""
VCL Terminal Animation
High-quality terminal animation with minimal resource usage
"""
import curses
import time
import sys

from engine.renderer import Renderer
from engine.animation import AnimationManager
from styles.fonts import FontManager
from styles.colors import color_manager
import config


def main(stdscr):
    """Main animation loop"""
    try:
        # Initialize renderer
        renderer = Renderer(stdscr)

        # Initialize color manager
        color_manager.init_colors()

        # Initialize font manager with scaling
        font_manager = FontManager(config.FONTS, scale_factor=config.FONT_SCALE_FACTOR)

        # Initialize animation manager
        animation_manager = AnimationManager(
            renderer=renderer,
            font_manager=font_manager,
            text=config.TEXT,
            sequence=config.ANIMATION_SEQUENCE,
            duration_per_effect=config.DURATION_PER_STYLE
        )

        # Show startup message
        renderer.clear()
        height, width = renderer.get_dimensions()

        startup_messages = [
            "VCL Animation",
            "",
            "Controls:",
            "  Q / ESC - Quit",
            "  N - Next effect",
            "  F - Next font",
            "",
            "Press any key to start..."
        ]

        start_y = (height - len(startup_messages)) // 2
        for i, msg in enumerate(startup_messages):
            renderer.draw_text_centered(start_y + i, msg)

        renderer.refresh()

        # Wait for user input
        stdscr.nodelay(0)
        stdscr.getch()
        stdscr.nodelay(1)

        # Main animation loop
        last_time = time.time()
        frame_count = 0
        fps_update_time = last_time

        while animation_manager.is_running():
            current_time = time.time()
            dt = current_time - last_time
            last_time = current_time

            # Check for terminal resize
            renderer.resize_check()

            # Handle input
            animation_manager.handle_input()

            # Update animation
            animation_manager.update(dt)

            # Render frame
            animation_manager.render()

            # FPS limiting
            frame_count += 1
            elapsed = time.time() - current_time
            sleep_time = max(0, config.FRAME_DELAY - elapsed)
            if sleep_time > 0:
                time.sleep(sleep_time)

            # Optional: Display FPS (for debugging)
            if current_time - fps_update_time >= 1.0:
                fps = frame_count / (current_time - fps_update_time)
                # Debug: show FPS in corner
                # renderer.draw_text(0, 0, f"FPS: {fps:.1f}")
                frame_count = 0
                fps_update_time = current_time

    except KeyboardInterrupt:
        pass
    except Exception as e:
        # Show error message before exiting
        curses.endwin()
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def run():
    """Entry point wrapper for curses"""
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("\nAnimation stopped.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    run()
