"""Run the radar test suite using pytest's command-line options."""

import sys

import pytest


if __name__ == "__main__":
    raise SystemExit(pytest.main(sys.argv[1:]))
