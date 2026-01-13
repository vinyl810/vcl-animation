"""Curses-based rendering engine with double buffering"""
import curses
from typing import List, Tuple, Optional


class Renderer:
    """Handles all terminal rendering operations"""

    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.height = 0
        self.width = 0
        self.buffer = []
        self.dirty_regions = set()

        self._setup_terminal()

    def _setup_terminal(self):
        """Setup terminal for animation"""
        curses.curs_set(0)  # Hide cursor
        self.stdscr.nodelay(1)  # Non-blocking input
        self.stdscr.timeout(0)

        # Enable better rendering
        try:
            curses.cbreak()  # React to keys instantly
            curses.noecho()  # Don't echo keys
        except:
            pass

        # Clear screen once at startup
        self.stdscr.clear()
        self.stdscr.refresh()

        self.height, self.width = self.stdscr.getmaxyx()

        # Initialize buffer
        self._init_buffer()

    def _init_buffer(self):
        """Initialize the display buffer"""
        self.buffer = [[' ' for _ in range(self.width)] for _ in range(self.height)]

    def resize_check(self) -> bool:
        """Check if terminal was resized"""
        new_height, new_width = self.stdscr.getmaxyx()
        if new_height != self.height or new_width != self.width:
            self.height = new_height
            self.width = new_width
            self._init_buffer()
            return True
        return False

    def clear(self):
        """Clear the screen buffer (not the visible screen)"""
        # Use erase() instead of clear() to prevent flickering
        # erase() clears the buffer but doesn't force a screen clear
        self.stdscr.erase()
        self._init_buffer()
        self.dirty_regions.clear()

    def draw_text(self, y: int, x: int, text: str, attr=0):
        """Draw text at position with attributes"""
        if y < 0 or y >= self.height:
            return

        for i, char in enumerate(text):
            col = x + i
            if 0 <= col < self.width:
                try:
                    self.stdscr.addch(y, col, char, attr)
                except curses.error:
                    pass  # Ignore errors at screen edges

    def draw_text_centered(self, y: int, text: str, attr=0):
        """Draw text centered horizontally"""
        x = max(0, (self.width - len(text)) // 2)
        self.draw_text(y, x, text, attr)

    def draw_ascii_art(self, lines: List[str], y_offset: int = 0, x_offset: int = 0,
                       color_func=None, center: bool = True):
        """
        Draw ASCII art with optional color function

        Args:
            lines: List of text lines
            y_offset: Vertical offset
            x_offset: Horizontal offset
            color_func: Function(line_idx, char_idx) -> color_attr
            center: Whether to center the art
        """
        if not lines:
            return

        # Calculate centering
        max_width = max(len(line) for line in lines)
        start_y = max(0, (self.height - len(lines)) // 2 + y_offset)

        for line_idx, line in enumerate(lines):
            y = start_y + line_idx
            if y >= self.height:
                break

            if center:
                x = max(0, (self.width - len(line)) // 2 + x_offset)
            else:
                x = x_offset

            for char_idx, char in enumerate(line):
                col = x + char_idx
                if col >= self.width:
                    break

                if char != ' ':
                    attr = 0
                    if color_func:
                        attr = color_func(line_idx, char_idx)
                        # If color_func returns -1, skip drawing this character
                        if attr == -1:
                            continue

                    try:
                        self.stdscr.addch(y, col, char, attr)
                    except curses.error:
                        pass

    def draw_line(self, y: int, x1: int, x2: int, char: str, attr=0):
        """Draw a horizontal line"""
        if y < 0 or y >= self.height:
            return

        x1 = max(0, x1)
        x2 = min(self.width - 1, x2)

        for x in range(x1, x2 + 1):
            try:
                self.stdscr.addch(y, x, char, attr)
            except curses.error:
                pass

    def draw_box(self, y1: int, x1: int, y2: int, x2: int, char: str = '#', attr=0):
        """Draw a box outline"""
        # Top and bottom
        for x in range(x1, x2 + 1):
            self.draw_text(y1, x, char, attr)
            self.draw_text(y2, x, char, attr)

        # Left and right
        for y in range(y1, y2 + 1):
            self.draw_text(y, x1, char, attr)
            self.draw_text(y, x2, char, attr)

    def refresh(self):
        """Refresh the screen using double buffering"""
        try:
            # Use noutrefresh + doupdate for better double buffering
            # This prevents flickering by updating the screen all at once
            self.stdscr.noutrefresh()
            curses.doupdate()
        except curses.error:
            pass

    def get_dimensions(self) -> Tuple[int, int]:
        """Get terminal dimensions (height, width)"""
        return self.height, self.width

    def get_key(self) -> Optional[int]:
        """Get keyboard input (non-blocking)"""
        try:
            return self.stdscr.getch()
        except:
            return None
