import subprocess
import json
from pathlib import Path

OUTPUT = []


def get_compilers(file):
    if file.suffix == ".c":
        return ["clang", "gcc"]
    elif file.suffix == ".f90":
        return ["flang", "gfortran"]
    return []


for file in Path("testcases/mutated").glob("*"):
    compilers = get_compilers(file)

    for compiler in compilers:
        proc = subprocess.run(
            [compiler, str(file)],
            capture_output=True,
            text=True
        )

        OUTPUT.append({
            "compiler": compiler,
            "file": str(file),
            "returncode": proc.returncode,
            "stderr": proc.stderr
        })

        print(f"Ran {compiler} on {file}")


Path("outputs/compiler_logs/results.json").write_text(
    json.dumps(OUTPUT, indent=4)
)

print("Saved all results")
