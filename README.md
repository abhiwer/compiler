# General-Purpose Compiler (Python)

Feature-based architecture with a clean compilation pipeline. Start with small, testable passes and grow toward a full toolchain.

## Project layout
- `docs/ARCHITECTURE.md`: high-level architecture, pipeline, and feature boundaries
- `src/compiler/cli.py`: command-line entrypoint
- `src/compiler/pipeline.py`: pipeline wiring and pass order
- `src/compiler/features/`: each feature owns its domain and TODOs
- `tests/`: test scaffolding

## Quick start
- Install: `pip install -e .`
- Run: `compiler --help`

## Features
Each feature directory contains a `TODO.md` with scoped work items.
