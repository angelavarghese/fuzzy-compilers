# Compiler Diagnostic Benchmark

## Overview
This project benchmarks compiler diagnostic quality across:
- Clang
- GCC
- Flang
- gfortran

It automatically:
1. Takes valid C and Fortran programs
2. Injects mutations/errors
3. Runs multiple compilers
4. Captures compiler diagnostics
5. Scores error quality
6. Generates an HTML benchmark report

## Project Structure

```
compiler-diagnostic-benchmark/
├── build.sh
├── run.sh
├── corpus/
├── src/
├── testcases/
├── outputs/
```

## Requirements

Install dependencies:

```bash
sudo apt update
sudo apt install -y clang llvm gcc gfortran flang python3 python3-pip
```

Optional Python packages:

```bash
pip install pandas matplotlib
```

## Build

```bash
chmod +x build.sh
./build.sh
```

## Run

```bash
chmod +x run.sh
./run.sh
```

This will:
- generate mutated testcases
- run compilers
- score outputs
- generate HTML report

## Open report

```bash
xdg-open outputs/report.html
```

## LLVM usage

LLVM/Clang is installed and used via:
- clang compiler execution
- flang compiler execution
- ast_mutator.cpp build target (LLVM integration scaffold)

Current AST mutator is a skeleton and will be extended with real Clang LibTooling mutations next.
