from pathlib import Path
import json

OUTPUT_DIR = Path("testcases/mutated")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

metadata = []


def save_metadata(filename, mutation, line):
    metadata.append({
        "file": filename,
        "mutation": mutation,
        "actual_line": line
    })


def missing_semicolon(code: str):
    lines = code.splitlines()
    for i, line in enumerate(lines):
        if "return 0;" in line:
            lines[i] = line.replace("return 0;", "return 0")
            return "\n".join(lines), i + 1
    return code, 1


def type_mismatch(code: str):
    lines = code.splitlines()
    for i, line in enumerate(lines):
        if "int x = add" in line:
            lines[i] = '    int x = "hello";'
            return "\n".join(lines), i + 1
    return code, 1


def undeclared_variable(code: str):
    lines = code.splitlines()
    for i, line in enumerate(lines):
        if "return a + b;" in line:
            lines[i] = "    return a + c;"
            return "\n".join(lines), i + 1
    return code, 1


MUTATIONS = {
    "missing_semicolon": missing_semicolon,
    "type_mismatch": type_mismatch,
    "undeclared_variable": undeclared_variable
}


def mutate_file(input_path: Path):
    code = input_path.read_text()

    for mutation_name, mutation_func in MUTATIONS.items():
        mutated, line = mutation_func(code)

        output_file = OUTPUT_DIR / f"{input_path.stem}_{mutation_name}{input_path.suffix}"
        output_file.write_text(mutated)

        save_metadata(output_file.name, mutation_name, line)

        print(f"Generated {output_file}")


def main():
    for folder in ["corpus/c", "corpus/fortran"]:
        for file in Path(folder).glob("*"):
            mutate_file(file)

    Path("outputs/mutation_metadata.json").write_text(
        json.dumps(metadata, indent=4)
    )


if __name__ == "__main__":
    main()
