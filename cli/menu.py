import sys
from typing import List
from core.terminal import TerminalUtils
from engine.gameRegistry import game_registry


class GameCLI:
    """Command-line interface for the terminal games application."""

    def __init__(self):
        self.terminal = TerminalUtils()

    def run(self):
        """Run the CLI interface."""
        self.show_welcome()
        self.show_menu()

    def show_welcome(self):
        """Show welcome screen."""
        self.terminal.clear_screen()
        width, height = self.terminal.get_terminal_size()

        title = "TERMINAL GAMES"
        subtitle = "Games that look like real work"

        # Center the title
        title_x = (width - len(title)) // 2
        subtitle_x = (width - len(subtitle)) // 2

        self.terminal.move_cursor(title_x, height // 2 - 2)
        print(title)
        self.terminal.move_cursor(subtitle_x, height // 2 - 1)
        print(subtitle)

        self.terminal.move_cursor(1, height)
        print("Press any key to continue...")
        self.terminal.wait_for_key()

    def show_menu(self):
        """Show the main menu."""
        while True:
            self.terminal.clear_screen()
            games = game_registry.list_games()

            if not games:
                print("No games available. Please add some games to the games/ directory.")
                return

            print("Available Games:")
            print("=" * 20)

            for i, game_name in enumerate(games, 1):
                name, description = game_registry.get_game_info(game_name)
                print(f"{i}. {name}")
                if description:
                    print(f"   {description}")
                print()

            print("0. Exit")
            print()

            choice = self.get_choice(len(games))

            if choice == 0:
                break
            elif 1 <= choice <= len(games):
                game_name = games[choice - 1]
                self.run_game(game_name)

    def get_choice(self, max_choice: int) -> int:
        """Get user choice from menu."""
        while True:
            try:
                choice = int(self.terminal.get_input("Enter your choice: "))
                if 0 <= choice <= max_choice:
                    return choice
                else:
                    print(f"Please enter a number between 0 and {max_choice}")
            except ValueError:
                print("Please enter a valid number")

    def run_game(self, game_name: str):
        """Run a selected game."""
        game_class = game_registry.get_game(game_name)
        if game_class:
            try:
                game = game_class("", "")  # Will be initialized properly
                game.run()
            except Exception as e:
                print(f"Error running game {game_name}: {e}")
                self.terminal.get_input("Press Enter to continue...")
        else:
            print(f"Game {game_name} not found")
            self.terminal.get_input("Press Enter to continue...")