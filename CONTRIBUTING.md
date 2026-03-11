# Contributing

## Contributions welcome

Contributions are welcome, be they in feature suggestions, bug reports or pull requests.

## Development and coding style

A few notes on this project's development and code style:

* Prefer writing code in a functional style, meaning to prefer functions over classes and producing new values over mutating existing values.
* Prefer re-implementing algorithms using only numpy over depending on opencv sklearn or similar amazing, but big libraries.
* This project is typed, even arrays, as far as possible. It should pass mypy typechecking (included in the pre-commit hook).
* Use numpy-style docstrings, with only spaces following, not preceding the colon. So `<parameter>: <type>` e.g. `mask: MaskArray`.
* Features are documented with an example in the README.
