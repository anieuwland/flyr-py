#!/usr/bin/env bash
set -euo pipefail

# Never publish from a branch, pull request or manual run, even at a tagged SHA.
if [[ "${TANGLED_PIPELINE_KIND:-}" != push || "${TANGLED_REF_TYPE:-}" != tag ]]; then
  echo "Not a tag push; skipping release."
  exit 0
fi
if [[ ! "${TANGLED_REF_NAME:-}" == v*.*.* ]]; then
  echo "Not a release tag; skipping release."
  exit 0
fi

: "${FLYR_CI_PYPI_UN:?Add the PyPI username to the repository pipeline secrets}"
: "${FLYR_CI_PYPI_PW:?Add the PyPI token to the repository pipeline secrets}"
: "${FLYR_CI_BB_UN:?Add the Bitbucket username to the repository pipeline secrets}"
: "${FLYR_CI_BB_PW:?Add the Bitbucket token to the repository pipeline secrets}"

printf '%s\n' "$TANGLED_REF_NAME" > VERSION.txt
# The Python 3.13 integration environment was created by an earlier check.
.venv-ci-3.13-integration/bin/python -m venv --clear .venv-ci-release
source .venv-ci-release/bin/activate
python -m pip install --upgrade pip setuptools wheel twine
version=$(python -c 'import version; print(version.get())')
rm -rf dist
python setup.py sdist
archive="dist/flyr-$version.tar.gz"
python -m pip install --only-binary=numpy,pillow "$archive"
python -m pip check
python -m twine check "$archive"

TWINE_USERNAME="$FLYR_CI_PYPI_UN" TWINE_PASSWORD="$FLYR_CI_PYPI_PW" \
  python -m twine upload "$archive" --non-interactive --disable-progress-bar --skip-existing

# Keep the existing public download location working during the move to Tangled.
curl --fail-with-body --silent --show-error \
  --user "$FLYR_CI_BB_UN:" \
  --header "Authorization: Bearer $FLYR_CI_BB_PW" \
  --form "files=@$archive" \
  --url https://api.bitbucket.org/2.0/repositories/nimmerwoner/flyr/downloads
