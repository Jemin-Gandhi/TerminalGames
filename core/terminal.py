import os
import sys
import shutil


class TerminalUtils:
    """Utilities for terminal operations."""

    @staticmethod
    def get_terminal_size():
        """Get the terminal size as (width, height)."""
        try:
            size = shutil.get_terminal_size()
            return size.columns, size.lines
        except:
            return 80, 24  # Default fallback

    @staticmethod
    def clear_screen():
        """Clear the terminal screen."""
        os.system('clear' if os.name == 'posix' else 'cls')

    @staticmethod
    def move_cursor(x: int, y: int):
        """Move cursor to position (x, y)."""
        print(f"\033[{y};{x}H", end="")

    @staticmethod
    def hide_cursor():
        """Hide the cursor."""
        print("\033[?25l", end="")

    @staticmethod
    def show_cursor():
        """Show the cursor."""
        print("\033[?25h", end="")

    @staticmethod
    def set_color(fg_color: int = 37, bg_color: int = 40):
        """Set text color. Default: white text on black background."""
        print(f"\033[{fg_color};{bg_color}m", end="")

    @staticmethod
    def reset_color():
        """Reset text color to default."""
        print("\033[0m", end="")

    @staticmethod
    def draw_box(x: int, y: int, width: int, height: int, title: str = ""):
        """Draw a box on the screen."""
        # Top border
        TerminalUtils.move_cursor(x, y)
        print("┌" + "─" * (width - 2) + "┐")

        # Title
        if title:
            TerminalUtils.move_cursor(x + 2, y)
            print(f" {title} ")

        # Sides
        for i in range(1, height - 1):
            TerminalUtils.move_cursor(x, y + i)
            print("│")
            TerminalUtils.move_cursor(x + width - 1, y + i)
            print("│")

        # Bottom border
        TerminalUtils.move_cursor(x, y + height - 1)
        print("└" + "─" * (width - 2) + "┘")

    @staticmethod
    def center_text(text: str, width: int):
        """Center text within a given width."""
        return text.center(width)

    @staticmethod
    def get_input(prompt: str = "") -> str:
        """Get user input with optional prompt."""
        if prompt:
            print(prompt, end="")
        return input().strip()

    @staticmethod
    def wait_for_key():
        """Wait for any key press."""
        try:
            if os.name == 'posix':
                import tty
                import termios
                fd = sys.stdin.fileno()
                old_settings = termios.tcgetattr(fd)
                try:
                    tty.setraw(sys.stdin.fileno())
                    sys.stdin.read(1)
                finally:
                    termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            else:
                import msvcrt
                msvcrt.getch()
        except (ImportError, OSError, termios.error):
            # Fallback for systems without termios or when running in non-interactive mode
            try:
                input("Press Enter to continue...")
            except:
                pass  # Just continue if input fails