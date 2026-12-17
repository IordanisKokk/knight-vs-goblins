from dataclasses import dataclass, field

from .Entity import Entity
from .types import EntityType, TerrainType

_TERRAIN_SYMBOLS = {
    TerrainType.FLOOR: ".",
    TerrainType.WALL: "#",
    TerrainType.EXIT: "E",
}
_ENTITY_SYMBOLS = {
    EntityType.NONE: ".",
    EntityType.KNIGHT: "K",
    EntityType.GOBLIN: "G",
    EntityType.ARCHER: "A",
}


@dataclass
class Board:
    dimensions: int
    entities: list[Entity | None] = field(init=False)
    terrain: list[TerrainType] = field(init=False)

    def __post_init__(self) -> None:
        self.entities = [None] * self.dimensions**2
        self.terrain = [TerrainType.FLOOR] * self.dimensions**2

    def print_terrain(self) -> None:
        """Print the terrain layer using one symbol per tile."""
        self._print_rows([_TERRAIN_SYMBOLS[tile] for tile in self.terrain])

    def print_entities(self) -> None:
        """Print the entity layer, showing empty cells as dots."""
        self._print_rows(
            [
                "." if entity is None else _ENTITY_SYMBOLS[entity.entity_type]
                for entity in self.entities
            ]
        )

    def print_board(self) -> None:
        """Print entities over terrain without changing either layer."""
        symbols = []
        for terrain, entity in zip(self.terrain, self.entities, strict=True):
            if entity is None or entity.entity_type is EntityType.NONE:
                symbols.append(_TERRAIN_SYMBOLS[terrain])
            else:
                symbols.append(_ENTITY_SYMBOLS[entity.entity_type])
        self._print_rows(symbols)

    def _print_rows(self, symbols: list[str]) -> None:
        for row in range(self.dimensions):
            start = row * self.dimensions
            print(*symbols[start : start + self.dimensions])
