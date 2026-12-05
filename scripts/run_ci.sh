#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
mkdir -p reports
"${PYTHON_BIN:-python3}" -m pytest \
  --junitxml=reports/junit.xml \
  --cov --cov-report=term-missing --cov-report=xml:reports/coverage.xml "$@"
