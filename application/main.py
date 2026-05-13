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
import games.snake  # noqa: F401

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