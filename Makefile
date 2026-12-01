NAME = a_maze_ing.py

PYTHON = python3
PIP = $(PYTHON) -m pip #pip installs packages for (in this case) python3
CONFIG = config.txt

# Development tools used by the required lint target (lint-target checks code for style & type problems)
DEV_PACKAGES = flake8 mypy

# --- Default target ---
all: run

# --- Install development dependencies ---
install:
	$(PIP) install $(DEV_PACKAGES)

# --- Run the maze generator ---
run:
	$(PYTHON) $(NAME) $(CONFIG)

# Example: make run CONFIG=my_config.txt

# --- Run the maze generator with Python's debugger ---
debug:
	$(PYTHON) -m pdb $(NAME) $(CONFIG)
	#pbd is Python's built-in debugger

# Example: make debug CONFIG=my_config.txt

# --- Run the required linters ---
lint:
	# run flake8 in current directory
	flake8 .
	# run mypy in current directory
	# warn when Any is returned instead of the type that is hinted
	# warn when # type: ignore is commented but there is no type error anymore
	# ignore third party libraries that ship no type information
	# forces you to annotate parameters and return values
	# type check function bodies even if they have no annotations in the
	# parameters and returns
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

# --- Run stricter linting ---
lint-strict:
	flake8 .
	mypy . --strict

# --- Remove Python cache and temporary files (python uses that to safe temporary compiled versions of the code) ---
clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} + 
	# vind, in deze directory, type directory, naam: __pycache__, ga niet dieper
	# in de gevonden dirs, voer uit:, remove, recursief negeer errors, in
	# gevonden paden, in een enkele remove call
	find . -type f -name "*.pyc" -delete
	# vind, in deze dir, type file, naam: *.pyc, verwijder
	# bedoeld voor leftovers (.pyc files zitten in __pycache__ folders)
	rm -rf .mypy_cache .pytest_cache .ruff_cache
	# verwijder precies deze 3 files (mypy checker, pytest, ruff linter)

.PHONY: all install run debug lint lint-strict clean
# run deze commands ook wanneer een file (per ongeluk) dezelfde naam heeft
