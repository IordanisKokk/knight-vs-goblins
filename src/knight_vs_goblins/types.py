from enum import Enum


class EntityType(Enum):
    """Enum containing KNIGHT, GOBLIN, ARCHER"""

    NONE = 0
    KNIGHT = 1
    GOBLIN = 2
    ARCHER = 3


class TerrainType(Enum):
    """Enum containing FLOOR, WALL, EXIT"""

    FLOOR = 1
    WALL = 2
    EXIT = 3
