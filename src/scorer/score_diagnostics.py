import json
import re
from pathlib import Path

EXPECTED = {
    "missing_semicolon": ["expected", ";", "before"],
    "type_mismatch": ["int", "type", "char"],
    "undeclared_variable": ["undeclared", "identifier"]
}

FIXIT_KEYWORDS = [
    "did you mean",
    "note:",
    "insert",
    "replace",
    "fixit"
]


def extract_line(stderr):
    match = re.search(r":(\\d+):(\\d+)", stderr)
    if match:
        return int(match.group(1))
    return None


def diagnosis_score(stderr, mutation):
    keywords = EXPECTED.get(mutation, [])
    matches = sum(1 for kw in keywords if kw in stderr.lower())

    if not keywords:
        return 0

    return 40 * (matches / len(keywords))


def location_score(actual, predicted):
    if predicted is None:
        return 0

    distance = abs(actual - predicted)
    return max(0, 25 - distance * 5)


def fixit_score(stderr):
    stderr = stderr.lower()

    score = 0

    if any(k in stderr for k in FIXIT_KEYWORDS):
        score += 10

    if ";" in stderr or "insert" in stderr or "replace" in stderr:
        score += 10

    return min(score, 20)


def clarity_score(stderr):
    stderr = stderr.lower()
    score = 0

    if any(x in stderr for x in ["int", "char", "float", "type"]):
        score += 5

    if any(x in stderr for x in ["identifier", "function", "variable", "undeclared"]):
        score += 5

    if ":" in stderr or "line" in stderr:
        score += 5

    return min(score, 15)


results = json.loads(
    Path("outputs/compiler_logs/results.json").read_text()
)

metadata = json.loads(
    Path("outputs/mutation_metadata.json").read_text()
)

meta_lookup = {m["file"]: m for m in metadata}

final_scores = []

for result in results:
    file_name = Path(result["file"]).name
    stderr = result["stderr"]

    meta = meta_lookup.get(file_name)

    if not meta:
        continue

    mutation = meta["mutation"]
    actual_line = meta["actual_line"]
    predicted_line = extract_line(stderr)

    d_score = diagnosis_score(stderr, mutation)
    l_score = location_score(actual_line, predicted_line)
    f_score = fixit_score(stderr)
    c_score = clarity_score(stderr)

    total = d_score + l_score + f_score + c_score

    final_scores.append({
        "compiler": result["compiler"],
        "file": file_name,
        "diagnosis": round(d_score, 2),
        "location": round(l_score, 2),
        "fixit": round(f_score, 2),
        "clarity": round(c_score, 2),
        "total": round(total, 2)
    })

Path("outputs/scores/scores.json").write_text(
    json.dumps(final_scores, indent=4)
)

print("Advanced scoring complete")
