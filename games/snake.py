import random
import time
from enum import Enum
from typing import List, Tuple
from engine.baseGame import BaseGame
from engine.gameRegistry import register_game
from core.terminal import TerminalUtils


class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


@register_game
class SnakeGame(BaseGame):
    """Classic Snake game for terminal."""

    def __init__(self, name: str, description: str):
        super().__init__("Snake", "Classic snake game - eat food and grow!")
        self.terminal = TerminalUtils()
        self.board_width = 40
        self.board_height = 20
        self.snake: List[Tuple[int, int]] = []
        self.direction = Direction.RIGHT
        self.food: Tuple[int, int] = (0, 0)
        self.score = 0
        self.game_over = False
        self.speed = 0.15  # seconds between moves
        self.last_move_time = 0

    def initialize(self):
        """Initialize the game."""
        self.terminal.clear_screen()
        self.terminal.hide_cursor()

        # Initialize snake in the middle
        center_x = self.board_width // 2
        center_y = self.board_height // 2
        self.snake = [(center_x, center_y), (center_x - 1, center_y), (center_x - 2, center_y)]

        # Set initial direction
        self.direction = Direction.RIGHT

        # Place initial food
        self._place_food()

        self.score = 0
        self.game_over = False

    def update(self):
        """Update game logic."""
        import time
        current_time = time.time()

        # Only move if enough time has passed
        if current_time - self.last_move_time < self.speed:
            return

        self.last_move_time = current_time

        if self.game_over:
            return

        # Move snake
        head = self.snake[0]
        new_head = (head[0] + self.direction.value[0], head[1] + self.direction.value[1])

        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= self.board_width or
            new_head[1] < 0 or new_head[1] >= self.board_height):
            self.game_over = True
            return

        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return

        # Add new head
        self.snake.insert(0, new_head)

        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            self._place_food()
            # Speed up slightly as score increases
            self.speed = max(0.08, 0.15 - (self.score // 100) * 0.02)
        else:
            # Remove tail if no food eaten
            self.snake.pop()

    def render(self):
        """Render the game."""
        self.terminal.clear_screen()

        # Draw title and score
        title = f"SNAKE - Score: {self.score}"
        self.terminal.move_cursor((self.board_width - len(title)) // 2, 0)
        print(title)

        # Draw border
        self.terminal.move_cursor(0, 1)
        print("┌" + "─" * self.board_width + "┐")

        for y in range(self.board_height):
            self.terminal.move_cursor(0, y + 2)
            print("│")

            for x in range(self.board_width):
                pos = (x, y)
                if pos in self.snake:
                    if pos == self.snake[0]:
                        print("●", end="")  # Snake head
                    else:
                        print("○", end="")  # Snake body
                elif pos == self.food:
                    print("🍎", end="")  # Food
                else:
                    print(" ", end="")

            self.terminal.move_cursor(self.board_width + 1, y + 2)
            print("│")

        self.terminal.move_cursor(0, self.board_height + 2)
        print("└" + "─" * self.board_width + "┘")

        # Draw instructions
        instructions = [
            "Use WASD to move",
            "Eat the apple (🍎) to grow and score points",
            "Avoid hitting walls or yourself!",
            "Press Q to quit"
        ]

        for i, instruction in enumerate(instructions):
            self.terminal.move_cursor(0, self.board_height + 4 + i)
            print(instruction)

        # Game over message
        if self.game_over:
            game_over_msg = "GAME OVER!"
            self.terminal.move_cursor((self.board_width - len(game_over_msg)) // 2, self.board_height // 2 + 2)
            print(game_over_msg)

            final_score_msg = f"Final Score: {self.score}"
            self.terminal.move_cursor((self.board_width - len(final_score_msg)) // 2, self.board_height // 2 + 3)
            print(final_score_msg)

            restart_msg = "Press R to restart or Q to quit"
            self.terminal.move_cursor((self.board_width - len(restart_msg)) // 2, self.board_height // 2 + 5)
            print(restart_msg)

    def handle_input(self, input_char: str):
        """Handle user input."""
        if input_char.lower() == 'q':
            self.quit()
            return

        if self.game_over:
            if input_char.lower() == 'r':
                self.initialize()  # Restart game
            return

        # Direction controls
        if input_char.lower() == 'w':
            if self.direction != Direction.DOWN:
                self.direction = Direction.UP
        elif input_char.lower() == 's':
            if self.direction != Direction.UP:
                self.direction = Direction.DOWN
        elif input_char.lower() == 'a':
            if self.direction != Direction.RIGHT:
                self.direction = Direction.LEFT
        elif input_char.lower() == 'd':
            if self.direction != Direction.LEFT:
                self.direction = Direction.RIGHT

    def _place_food(self):
        """Place food in a random empty location."""
        while True:
            x = random.randint(0, self.board_width - 1)
            y = random.randint(0, self.board_height - 1)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def cleanup(self):
        """Clean up."""
        self.terminal.show_cursor()
        super().cleanup()