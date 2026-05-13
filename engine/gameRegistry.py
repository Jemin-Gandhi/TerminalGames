from typing import Dict, Type, List
from engine.baseGame import BaseGame


class GameRegistry:
    """Registry for managing available games."""

    def __init__(self):
        self._games: Dict[str, Type[BaseGame]] = {}

    def register_game(self, game_class: Type[BaseGame]):
        """Register a game class."""
        game_instance = game_class("", "")  # Temporary instance to get name
        self._games[game_instance.name.lower()] = game_class

    def get_game(self, name: str) -> Type[BaseGame]:
        """Get a game class by name."""
        return self._games.get(name.lower())

    def list_games(self) -> List[str]:
        """List all registered game names."""
        return list(self._games.keys())

    def get_game_info(self, name: str) -> tuple[str, str]:
        """Get game name and description."""
        game_class = self.get_game(name)
        if game_class:
            instance = game_class("", "")
            return instance.name, instance.description
        return "", ""


# Global registry instance
game_registry = GameRegistry()


def register_game(game_class: Type[BaseGame]):
    """Decorator to register a game."""
    game_registry.register_game(game_class)
    return game_class