# knight-vs-goblins

A Python research project whose long-term goal is a turn-based, grid-based game
environment for experimentally comparing traditional reinforcement learning
agents with LLM agents interacting through the Model Context Protocol (MCP).

The repository currently includes basic board and entity data models, terrain
and entity enums, and console rendering. Turn handling, game mechanics, agent
interfaces, and RL/MCP integrations are deferred.

## Development setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
these commands from the repository root:

```sh
uv python install 3.12
uv sync --locked
```

Python is restricted to the 3.12 series. uv creates `.venv`, installs the package
in editable mode, and installs pytest, Ruff, and mypy from `uv.lock`. No runtime
dependencies are required. Virtual environment activation is optional when using
`uv run`.

## Run the board demo

Run the entry module from the repository root:

```sh
uv run --locked python -m knight_vs_goblins.main
```

The demo prints an empty board using the `DIMENSIONS_N` setting in `main.py`.
Run it as a module so Python resolves the package's relative imports correctly.

The board stores terrain and entities in separate flat lists, with index
`row * dimensions + column`. Each renderer prints space-separated rows without
changing either layer:

- `print_terrain()` displays floor (`.`), wall (`#`), and exit (`E`) tiles.
- `print_entities()` displays knights (`K`), goblins (`G`), and archers (`A`), with
  `.` for empty cells (`None` or `EntityType.NONE`).
- `print_board()` displays each occupying entity, or its underlying terrain when
  the entity cell is empty.

## Development checks

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked pytest
```

Apply formatting with `uv run --locked ruff format .`. Add a development dependency
with `uv add --dev <package>`; this updates both `pyproject.toml` and `uv.lock`.

GitHub Actions runs the same checks on pushes and pull requests using Python 3.12
and uv 0.10.8. CI uses `--locked` to reject a stale lockfile.

## Project structure

```text
.github/workflows/ci.yml           # CI checks
.gitignore                         # Generated files and local configuration
.python-version                    # uv's Python 3.12 selection
pyproject.toml                     # Package metadata, dependencies, tool settings
README.md                          # Research objective and development instructions
src/knight_vs_goblins/
    __init__.py                    # Package marker
    Board.py                       # Flat terrain/entity layers and rendering
    Entity.py                      # Entity data model
    types.py                       # Terrain and entity enums
    main.py                        # Console demo
tests/
    test_package.py                # Package import smoke test
    test_board_rendering.py        # Symbols, overlays, and non-mutation checks
uv.lock                            # Resolved dependency versions
```

The `src` layout keeps imports dependent on installing the package. `uv_build`
provides packaging without custom build configuration. Ruff checks Python errors,
imports, modern syntax, and common bugs, and handles formatting. mypy checks the
source and tests in strict mode. pytest uses importlib mode without modifying the
Python import path.
