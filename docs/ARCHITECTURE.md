# Architecture

## Goals
- Build a general-purpose compiler in Python
- Use a feature-based architecture (each feature owns its code and TODOs)
- Keep the pipeline explicit and testable

## Compilation pipeline (target state)
1) Lexing
2) Parsing
3) AST construction
4) Semantic analysis (scopes, types, name resolution)
5) IR lowering
6) Optimization passes
7) Code generation (VM or native backend)
8) Runtime + standard library
9) Tooling (errors, diagnostics, debug info)

## Feature boundaries
- `lexer`: tokenization and source locations
- `parser`: grammar, parse tables/LL/LR, CST/AST construction
- `ast`: AST node definitions and helpers
- `sema`: scope, type system, name resolution, and diagnostics
- `ir`: intermediate representation and builders
- `optimizer`: constant folding, DCE, inlining, and pass pipeline
- `codegen`: emission to LLVM IR or custom backend
- `runtime`: runtime support (memory, strings, error handling)
- `stdlib`: standard library surface and bindings
- `tooling`: errors, debug info, CLI, and integration helpers

## Conventions
- Each feature has its own Python package and `TODO.md`
- Shared types go in `src/compiler/` if they are cross-cutting
- Keep each stage pure when possible, with explicit inputs/outputs
