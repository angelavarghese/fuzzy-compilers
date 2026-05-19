#!/bin/bash

python3 src/mutator/simple_mutator.py
python3 src/runners/run_compilers.py
python3 src/scorer/score_diagnostics.py
python3 src/report/generate_report.py
