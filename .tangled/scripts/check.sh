#!/usr/bin/env bash
set -euo pipefail

version="${1:?Expected Python version}"
check="${2:?Expected integration, static or precommit}"

case "$version" in
  # Python 3.9 is no longer available in recent nixpkgs releases.
  3.9) registry=github:NixOS/nixpkgs/50ab793786d9de88ee30ec4e4c24fb4236fc2674 ;;
  3.10|3.11|3.12|3.13|3.14)
    registry=github:NixOS/nixpkgs/b6018f87da91d19d0ab4cf979885689b469cdd41 ;;
  *) echo "Unsupported Python version: $version" >&2; exit 1 ;;
esac
case "$check" in
  integration|static|precommit) ;;
  *) echo "Unknown check: $check" >&2; exit 1 ;;
esac

# Build without adding Python to the profile: multiple Python packages conflict
# over bin/python3. Each check gets its own interpreter and fresh virtualenv.
python_root=$(nix build --no-link --print-out-paths "$registry#python${version//./}")
venv=".venv-ci-$version-$check"
"$python_root/bin/python$version" --version
"$python_root/bin/python$version" -m venv --clear "$venv"
source "$venv/bin/activate"
python -m pip install --upgrade pip setuptools wheel

case "$check" in
  integration)
    python -m pip install --only-binary=numpy,pillow . -r tests/requirements.txt
    python -m pytest tests/*.py
    ;;
  static)
    python -m pip install 'mypy>=1.11.0,<1.18.0' black==22.8.0
    python -m pip install --only-binary=numpy,pillow .
    python -m mypy flyr
    find flyr -type f -name '*.py' -exec black --check {} +
    ;;
  precommit)
    python -m pip install pre-commit==4.0.1
    python -m pre_commit run --all-files
    ;;
esac
