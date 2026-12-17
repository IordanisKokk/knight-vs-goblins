"""Rendering tests for the board's separate flat layers."""

from collections.abc import Callable
from copy import deepcopy

import pytest

from knight_vs_goblins.Board import Board
from knight_vs_goblins.Entity import Entity
from knight_vs_goblins.types import EntityType, TerrainType


@pytest.fixture
def board() -> Board:
    board = Board(3)
    board.terrain = [
        TerrainType.FLOOR,
        TerrainType.WALL,
        TerrainType.EXIT,
        TerrainType.EXIT,
        TerrainType.FLOOR,
        TerrainType.WALL,
        TerrainType.WALL,
        TerrainType.EXIT,
        TerrainType.FLOOR,
    ]
    knight, goblin, archer, empty = [
        Entity(
            entity_type=entity_type,
            max_hp=10,
            current_hp=10,
            attack_damage=2,
            armour=1,
            attack_range=1,
        )
        for entity_type in (
            EntityType.KNIGHT,
            EntityType.GOBLIN,
            EntityType.ARCHER,
            EntityType.NONE,
        )
    ]
    board.entities = [None, knight, goblin, archer, None, None, None, empty, None]
    return board


@pytest.mark.parametrize(
    ("render", "expected"),
    [
        (Board.print_terrain, ". # E\nE . #\n# E .\n"),
        (Board.print_entities, ". K G\nA . .\n. . .\n"),
        (Board.print_board, ". K G\nA . #\n# E .\n"),
    ],
    ids=["terrain", "entities", "combined"],
)
def test_rendering_preserves_layers(
    board: Board,
    capsys: pytest.CaptureFixture[str],
    render: Callable[[Board], None],
    expected: str,
) -> None:
    before = deepcopy(board)
    terrain_layer = board.terrain
    entity_layer = board.entities
    entity_references = tuple(board.entities)

    render(board)

    assert capsys.readouterr().out == expected
    assert board == before
    assert board.terrain is terrain_layer
    assert board.entities is entity_layer
    assert all(
        entity is original
        for entity, original in zip(board.entities, entity_references, strict=True)
    )


@pytest.mark.parametrize(
    "render",
    [Board.print_terrain, Board.print_entities, Board.print_board],
    ids=["terrain", "entities", "combined"],
)
def test_zero_size_board_prints_nothing(
    capsys: pytest.CaptureFixture[str], render: Callable[[Board], None]
) -> None:
    render(Board(0))

    assert capsys.readouterr().out == ""
