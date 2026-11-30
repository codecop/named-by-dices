# 03 Roguelike

Console roguelike in plain Python (3.13) with an ANSI terminal UI. See [requirements.md](requirements.md).

## Build and test

No third-party runtime dependencies; the dev requirements (pylint, flake8) live in [requirements.txt](requirements.txt) — `pip install -r requirements.txt` (the CI action installs them the same way); add `coverage` locally for the coverage report.

Two build scripts: [test.sh](test.sh) runs the tests, [run.sh](run.sh) runs the game (the CI action calls both):

```
./test.sh
./run.sh [--seed N] [--data game.txt] [--save savegame.json] [--ui tty|stdin]
```

or directly:

```
python3 -m unittest discover -s test -t . -p '*_test.py'
python3 -m src.main [--seed N] [--data game.txt] [--save savegame.json] [--ui tty|stdin]
```

Lint (strict): `flake8 src test` and `PYTHONPATH=. pylint src test` (10.00/10).
Coverage (100%, branch coverage): `coverage run -m unittest discover -s test -t . -p '*_test.py'` then `coverage report -m` and `coverage html -d docs/coverage-report`; documents in [docs/coverage.md](docs/coverage.md) and [docs/coverage-report](docs/coverage-report).

## Run

```
./run.sh [--seed N]
```

Keys (also shown as a table below the message line): `[W][A][D][X]` or arrow keys move and attack, `[Q][E][Y][C]` or numpad `[7][9][1][3]` move diagonally, `[.]` rest, `[>]` descend, `[<]` ascend, `[,]` pick up, `[I]` inventory, `[T]` wield weapon, `[Shift-W]` wear armour, `[P]` quaff potion, `[R]` read scroll, `[Z]` zap wand, `[S]` save game, `[Shift-Q]` quit, `[?]` help.

Story arc: the dragon has stolen the Golden Die. Descend to the deepest level, take the artefact from the dragon's hall and escape via the up stairs on depth 1. If a saved game exists, the start menu offers to load it.

## UI seam

The game logic talks to a thin IO port (`ArollaBusinessFactory`: read command / write frame / save game); rendering is a pure function (`business_helper.utils_default`). Two UIs sit on the port: `--ui tty` (default on a terminal: `getch` via `msvcrt`/`termios`, arrow keys, ANSI) and `--ui stdin` (line-based test UI: one command per line on stdin, e.g. `h`, `down`, `get`, `save`, `wear`, `quit`; EOF quits; default when stdin is piped). Example: `printf 'h\nl\ns\nquit\n' | python3 -m src.main --ui stdin --seed 1`.

## Game data

Everything about the world is configurable in [game.txt](game.txt): map size, depth, room count, field of view, start HP, monsters (letter, name, hp, attack, defence, xp, minimum depth), the friendly helper NPC, items (kind, letter, name, power) and traps. Add one line to extend the game. Override with `--data FILE`.

## Layout

```
src/        game code (config, dungeon generation, items, player, monsters, combat, fov, renderer, input, save/load, game engine, entry point)
test/       plain unittest suite, next to src
docs/       documents: coverage (coverage.md, coverage-report/), player test plan (test_plan.md) and demo video (demo.gif, frame-*.png)
game.txt    configurable game data
test.sh     run the unit tests (used by the CI action)
run.sh      run the game (CI smoke-runs it via `--ui stdin`)
```

## Naming

All code names (files, classes, methods, fields, variables, parameters) are random dice names from `../bin/dices`, following the `naming` skill. Only test method names are descriptive (`test_<state>_<act>_<expected>`).
