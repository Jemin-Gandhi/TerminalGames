import random
from engine.baseGame import BaseGame
from engine.gameRegistry import register_game
from core.terminal import TerminalUtils


@register_game
class NumberGuessingGame(BaseGame):
    """A simple number guessing game."""

    def __init__(self, name: str, description: str):
        super().__init__("Number Guessing", "Guess the secret number between 1 and 100")
        self.secret_number = 0
        self.guesses = 0
        self.max_guesses = 10
        self.game_won = False
        self.terminal = TerminalUtils()

    def initialize(self):
        """Initialize the game."""
        self.secret_number = random.randint(1, 100)
        self.guesses = 0
        self.game_won = False
        self.terminal.clear_screen()
        # Don't hide cursor for this game since we need input

    def update(self):
        """Update game logic."""
        pass  # Logic is handled in input

    def render(self):
        """Render the game."""
        self.terminal.clear_screen()
        width, height = self.terminal.get_terminal_size()

        # Draw title
        title = "NUMBER GUESSING GAME"
        title_x = (width - len(title)) // 2
        self.terminal.move_cursor(title_x, 2)
        print(title)

        # Draw instructions
        instructions = [
            "I'm thinking of a number between 1 and 100.",
            f"You have {self.max_guesses - self.guesses} guesses left.",
            "",
            "Enter your guess:"
        ]

        for i, line in enumerate(instructions):
            line_x = (width - len(line)) // 2
            self.terminal.move_cursor(line_x, 5 + i)
            print(line)

        # Show previous guesses if any
        if self.guesses > 0:
            status_y = 10
            if hasattr(self, 'last_message'):
                msg_x = (width - len(self.last_message)) // 2
                self.terminal.move_cursor(msg_x, status_y)
                print(self.last_message)

    def handle_input(self, input_char: str):
        """Handle user input."""
        if input_char == '\n' or input_char == '\r':
            return  # Wait for full input

        # For simplicity, let's use blocking input for this game
        # In a real implementation, we'd collect input character by character
        pass

    def run(self):
        """Override run to use blocking input for this simple game."""
        self.initialize()
        self.running = True

        while self.running and not self.game_won and self.guesses < self.max_guesses:
            self.render()

            try:
                guess_input = self.terminal.get_input()
                if not guess_input:  # Empty input, skip
                    continue

                guess = int(guess_input)
                self.guesses += 1

                if guess < self.secret_number:
                    self.last_message = "Too low! Try again."
                elif guess > self.secret_number:
                    self.last_message = "Too high! Try again."
                else:
                    self.game_won = True
                    self.last_message = f"Congratulations! You guessed it in {self.guesses} tries!"
            except ValueError:
                self.last_message = "Please enter a valid number."
            except KeyboardInterrupt:
                break

        self.render()

        if self.game_won:
            print("\nYou won!")
        else:
            print(f"\nGame over! The number was {self.secret_number}")

        self.terminal.get_input("Press Enter to continue...")
        self.quit()

    def cleanup(self):
        """Clean up."""
        super().cleanup()