# TerminalGames
A terminal application for playing games that look like real work.

## Architecture

The TerminalGames application is built with a modular architecture:

- `application/main.py` - Main entry point
- `cli/menu.py` - Command-line interface for game selection
- `engine/` - Game engine core
  - `baseGame.py` - Abstract base class for all games
  - `gameRegistry.py` - Game registration system
- `core/terminal.py` - Terminal utilities and helpers
- `games/` - Individual game implementations

## Creating a New Game

To create a new game:

1. Create a new file in the `games/` directory
2. Inherit from `BaseGame` in `engine/baseGame.py`
3. Implement the required abstract methods:
   - `initialize()` - Set up game state
   - `update()` - Update game logic
   - `render()` - Draw the game to terminal
   - `handle_input(input_char)` - Process user input
4. Decorate the class with `@register_game` from `engine.gameRegistry`
5. Import the game module in `application/main.py`

Example:

```python
from engine.baseGame import BaseGame
from engine.gameRegistry import register_game

@register_game
class MyGame(BaseGame):
    def __init__(self, name, description):
        super().__init__("My Game", "A description of my game")

    def initialize(self):
        # Set up game state
        pass

    def update(self):
        # Update game logic
        pass

    def render(self):
        # Draw to terminal
        pass

    def handle_input(self, input_char):
        # Handle input
        pass
```

## Running the Application

```bash
python3 application/main.py
```

## Terminal Utilities

The `core.terminal.TerminalUtils` class provides utilities for:
- Screen clearing and cursor control
- Color output
- Box drawing
- Input handling
- Terminal size detection
