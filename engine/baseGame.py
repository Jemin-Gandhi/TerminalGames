import abc
import time
import os
import sys


class BaseGame(abc.ABC):
    """Base class for all terminal games."""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.running = False

    @abc.abstractmethod
    def initialize(self):
        """Initialize the game state."""
        pass

    @abc.abstractmethod
    def update(self):
        """Update game logic."""
        pass

    @abc.abstractmethod
    def render(self):
        """Render the game to the terminal."""
        pass

    @abc.abstractmethod
    def handle_input(self, input_char: str):
        """Handle user input."""
        pass

    def run(self):
        """Main game loop."""
        self.initialize()
        self.running = True

        try:
            while self.running:
                self.update()
                self.render()
                self._handle_user_input()
        except KeyboardInterrupt:
            self.quit()
        finally:
            self.cleanup()

    def quit(self):
        """Quit the game."""
        self.running = False

    def cleanup(self):
        """Clean up resources."""
        # Clear screen and reset cursor
        os.system('clear' if os.name == 'posix' else 'cls')

    def _handle_user_input(self):
        """Get and handle user input."""
        try:
            # Non-blocking input for games that need it
            import select
            import tty
            import termios

            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(sys.stdin.fileno())
                if select.select([sys.stdin], [], [], 0.1)[0]:
                    char = sys.stdin.read(1)
                    self.handle_input(char)
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        except (ImportError, OSError):
            # Fallback for systems without termios or non-interactive terminals
            pass

    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('clear' if os.name == 'posix' else 'cls')

    def move_cursor(self, x: int, y: int):
        """Move cursor to position (x, y)."""
        print(f"\033[{y};{x}H", end="")

    def hide_cursor(self):
        """Hide the cursor."""
        print("\033[?25l", end="")

    def show_cursor(self):
        """Show the cursor."""
        print("\033[?25h", end="")

    def set_color(self, fg_color: int = 37, bg_color: int = 40):
        """Set text color. Default: white text on black background."""
        print(f"\033[{fg_color};{bg_color}m", end="")

    def reset_color(self):
        """Reset text color to default."""
        print("\033[0m", end="")