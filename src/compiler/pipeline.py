"""Pipeline orchestration.

This module wires the stages together. Individual stages live in features.
"""
from __future__ import annotations

from pathlib import Path


def compile_source(path: str, emit: str = "ir") -> None:
    _ = Path(path)
    # TODO: wire lexer -> parser -> ast -> sema -> ir -> optimizer -> codegen
    # TODO: dispatch emit targets for tokens/ast/ir
    raise NotImplementedError("Pipeline not implemented")
