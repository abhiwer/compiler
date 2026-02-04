"""CLI entrypoint for the compiler."""
from __future__ import annotations

import argparse

from compiler.pipeline import compile_source


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="compiler")
    parser.add_argument("source", nargs="?", help="Source file path")
    parser.add_argument("--emit", default="ir", choices=["ir", "ast", "tokens"])
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.source:
        parser.print_help()
        return 2

    compile_source(args.source, emit=args.emit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
