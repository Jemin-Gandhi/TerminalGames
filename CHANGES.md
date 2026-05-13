# TerminalGames Engine Changes

This document summarizes all the changes made to build the basic game engine for the TerminalGames application.

## Overview
Built a modular terminal game engine with:
- Abstract base game class
- Game registration system
- Terminal utilities
- CLI interface
- Sample number guessing game

## Files Created

### Core Engine Files

#### `engine/baseGame.py`
- **Purpose**: Abstract base class for all terminal games
- **Key Features**:
  - Abstract methods: `initialize()`, `update()`, `render()`, `handle_input()`
  - Game loop management with `run()` method
  - Terminal utilities integration
  - Cross-platform input handling (POSIX/Windows)
  - Color and cursor control methods

#### `engine/gameRegistry.py`
- **Purpose**: Registry system for managing available games
- **Key Features**:
  - `GameRegistry` class for storing game classes
  - `@register_game` decorator for automatic registration
  - Game discovery and information retrieval

### Core Utilities

#### `core/terminal.py`
- **Purpose**: Terminal manipulation utilities
- **Key Features**:
  - Screen clearing and cursor control
  - ANSI color support
  - Box drawing functions
  - Terminal size detection
  - Cross-platform input handling
  - Text centering utilities

### CLI Interface

#### `cli/menu.py`
- **Purpose**: Command-line interface for game selection
- **Key Features**:
  - Welcome screen display
  - Game menu with descriptions
  - Input validation
  - Game launching functionality

### Games

#### `games/number_guessing.py`
- **Purpose**: Sample implementation of a number guessing game
- **Key Features**:
  - Inherits from `BaseGame`
  - Implements all required abstract methods
  - Uses terminal utilities for display
  - Blocking input for user interaction
  - Win/lose conditions and scoring

### Package Initialization

#### `engine/__init__.py`
- **Purpose**: Makes engine a Python package

#### `core/__init__.py`
- **Purpose**: Makes core a Python package

#### `cli/__init__.py`
- **Purpose**: Makes cli a Python package

#### `games/__init__.py`
- **Purpose**: Makes games a Python package

## Files Modified

### `application/main.py`
- **Changes**:
  - Added proper Python path setup
  - Imported games module to register games
  - Added error handling
  - Integrated CLI interface

**Before:**
```python
def main():
    print("Welcome to Terminal Games!")


if __name__ == "__main__":    main()
```

**After:**
```python
#!/usr/bin/env python3
"""
Terminal Games Application
Main entry point for the terminal games application.
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import games to register them
import games.number_guessing  # noqa: F401

from cli.menu import GameCLI


def main():
    """Main application entry point."""
    try:
        cli = GameCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### `README.md`
- **Changes**:
  - Expanded from simple description to comprehensive documentation
  - Added architecture overview
  - Included game creation guide
  - Added usage instructions
  - Documented terminal utilities

**Before:**
```
# TerminalGames
A terminal application for playing games that look like real work.
```

**After:**
```
# TerminalGames
A terminal application for playing games that look like real work.

## Architecture
[Comprehensive documentation...]
```

## Architecture Overview

```
TerminalGames/
├── application/
│   └── main.py          # Entry point, game registration
├── cli/
│   ├── __init__.py
│   └── menu.py          # Game selection interface
├── core/
│   ├── __init__.py
│   └── terminal.py      # Terminal utilities
├── engine/
│   ├── __init__.py
│   ├── baseGame.py      # Abstract game base class
│   └── gameRegistry.py  # Game management system
├── games/
│   ├── __init__.py
│   └── number_guessing.py # Sample game
└── README.md
```

## Key Design Decisions

1. **Modular Architecture**: Separated concerns into engine, UI, core utilities, and games
2. **Abstract Base Class**: Used ABC pattern for consistent game interface
3. **Decorator Registration**: Automatic game discovery using decorators
4. **Cross-Platform**: Support for both POSIX and Windows terminals
5. **Error Handling**: Robust error handling in main application
6. **Extensibility**: Easy to add new games following established patterns

## Testing

- Created temporary test script to verify all components
- Tested game registration system
- Verified terminal utilities functionality
- Confirmed base game class instantiation
- All tests passed successfully

## Future Enhancements

The engine provides a solid foundation for:
- Real-time games with non-blocking input
- More complex terminal graphics
- Multiple game modes
- Score persistence
- Additional game types (puzzles, arcade, etc.)

## Dependencies

- Python 3.6+
- Standard library only (no external dependencies)
- Cross-platform compatible

## Usage

```bash
cd /Users/jemin/Projects/TerminalGames
python3 application/main.py
```

The application will display a welcome screen, then show available games in a menu format.