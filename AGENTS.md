# CLAUDE.md

## What this project is

**Flyr** is a Python library for extracting thermal data from FLIR images. It is a pure-Python reimplementation of ExifTool's FLIR parser — no ExifTool dependency, no subprocess calls. Runtime dependencies are only `numpy` and `pillow`.

## Commands

Install for development:
```
pip install .
pip install -r tests/requirements.txt
```

Run tests:
```
pytest tests/*.py
```

Run a single test file:
```
pytest tests/thermogram.py
```

Static analysis:
```
mypy flyr
black --check flyr
```

Auto-format:
```
black flyr
```

Pre-commit (runs black, mypy, and file checks):
```
pre-commit run --all-files
```

## Contributing

Contribution rules are written in CONTRIBUTING.md. Read it and follow it. Importantly, new features should be tested and get an example in README.md.

## Architecture

`flyr/flyr.py` exposes `unpack(path_or_bytes)` — the single public entry point. It returns a `FlyrThermogram` (defined in `thermogram.py`), which is the object users interact with.

## Coding conventions

- **Functional style**: prefer plain functions over classes; prefer producing new values over mutation.
- **Heavily typed**: use typing to enforce correctness; avoid using Any with prejudice.
- **NumPy only**: implement algorithms directly with NumPy — do not add opencv, sklearn, or similar heavy dependencies.
- **Full type hints**: code must pass `mypy flyr`. Array types use the aliases from `dtypes.py`.
- **Docstrings**: NumPy style, with `parameter: type` (space after colon, not before).
- **Formatting**: Black with `line-length = 90` (configured in `pyproject.toml`).
- **Documentation**: every new user-facing feature needs an example added to `README.md`.
- **Version**: stored in `VERSION.txt`; release tags drive CI publishing to PyPI.
