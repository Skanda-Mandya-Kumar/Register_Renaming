# Register_Renaming

Educational CPU microarchitecture simulator with independent C++17 and Python implementations.

## Motivation

While exploring out-of-order execution, I found it interesting that instructions can appear dependent just because they reuse a register name. I wanted to understand how hardware separates those false dependencies from real ones.

## Problem Statement

WAR and WAW hazards restrict scheduling; physical registers must also be reclaimed and recovered safely.

## Project Objectives

Explore mapping tables, free lists, retirement and rollback.

## Architecture

```mermaid
flowchart LR
 Decode --> RAT --> Allocate --> Retire
```

Read source tags before allocating a new destination. Retirement frees the old physical register; reverse rollback restores mappings. x0 stays immutable.

## Build and run

Clone the repository and run commands from its root. C++ requires CMake 3.16+ and a C++17 compiler; Python requires Python 3.10+ with no external dependencies.

### C++
```bash
cmake -S . -B build
cmake --build build
./build/simulator
```

### Python
```bash
python python/simulator.py
python python/test_model.py
```

## Layout
- cpp/main.cpp: standalone C++ model and example.
- python/simulator.py: reference model and example.
- python/test_model.py: deterministic assertion test.
- CMakeLists.txt: build configuration.
- docs/architecture.md: architecture notes.

## Configuration
Edit constructor arguments and example instructions in either implementation. The models are independent, not language bindings.

## Scope
Checkpoint is a pending-entry count, not a stable branch identifier. No physical values, readiness scoreboard or execution scheduler. No compilation, test execution or hardware validation is claimed yet.
