# Tank Game in Python

A clean, testable, and extensible 2D artillery/tank game built with **Pygame**. Battle the AI on a deformable terrain, adjust turret angle and shot power, and try to drain the opponent’s health first. Structured as a modern Python package using the `src/` layout, with CI, tests, and MIT license.

---

## Features
- Player vs. CPU turn-based artillery gameplay
- Keyboard controls:
  - **← / →**: move tank
  - **↑ / ↓**: adjust turret angle
  - **A / D**: decrease / increase shot power
  - **Space**: fire
  - **Esc**: pause/quit menu
- Wind and gravity for realistic projectiles
- Simple deformable terrain with craters on impact
- HUD for health, power, angle, and wind
- Procedural minimalist assets (no external images required)

---

## Project Structure
```
.
├── .editorconfig
├── .gitignore
├── LICENSE
├── pyproject.toml
├── README.md
├── src/
│   └── tank_game/
│       ├── __init__.py
│       ├── assets.py
│       ├── entities.py
│       ├── main.py
│       ├── physics.py
│       ├── settings.py
│       ├── terrain.py
│       ├── ui.py
│       └── utils.py
├── tests/
│   └── test_basic.py
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Getting Started

### 1) Prerequisites
- Python **3.11+**

### 2) Create & activate a virtual environment
```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# macOS/Linux
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install -e .
```
This installs `pygame` declared in `pyproject.toml` and the `tank_game` package in editable mode.

### 4) Run
```bash
python -m tank_game
```

> If your system has high-DPI scaling issues or fullscreen quirks, toggle the corresponding flags in `settings.py`.

---

## Controls
- **← / →**: move tank base left/right
- **↑ / ↓**: aim turret up/down
- **A / D**: decrease/increase power
- **Space**: fire shell
- **Esc**: pause/quit

---

## Configuration
Tweak gameplay in `src/tank_game/settings.py`:
- World size, gravity, wind ranges
- Tank speed limits, power min/max, damage model
- Colors and font sizes

---

## Tests
Run the unit tests:
```bash
pytest -q
```

---

## Packaging & Linting
This project is configured with a basic CI workflow (GitHub Actions) to run tests and lint checks.

You can add linters locally (e.g., `ruff`, `black`) if you like:
```bash
pip install ruff black
ruff check src tests
black src tests
```

---

## License
This project is released under the **MIT License**. See [LICENSE](./LICENSE).

---

## Author
**Mobin Yousefi** (GitHub: https://github.com/mobinyousefi-cs)

