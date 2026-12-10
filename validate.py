import csv, re, sys

REQUIRED = ["run_id","stage","status","duration_seconds","version"]
STAGES = {"processing","shipped","complete","received"}
STATUSES = {"pending","open","closed"}

def validate(path):
    errors = []
    try:
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != REQUIRED:
                errors.append(f"Header mismatch: {reader.fieldnames}")
                return errors
            rows = list(reader)
    except FileNotFoundError:
        return [f"File not found: {path}"]
    if not rows:
        return ["Empty file: no records"]
    seen = set()
    for i, r in enumerate(rows, start=2):
        if r["run_id"] in seen:
            errors.append(f"Row {i}: duplicate run_id {r['run_id']}")
        seen.add(r["run_id"])
        if not re.match(r"^RUN-\d{4}$", r["run_id"] or ""):
            errors.append(f"Row {i}: bad run_id {r['run_id']}")
        if r["stage"] not in STAGES:
            errors.append(f"Row {i}: bad stage {r['stage']}")
        if r["status"] not in STATUSES:
            errors.append(f"Row {i}: bad status {r['status']}")
        try:
            d = int(r["duration_seconds"])
            if d < 0:
                errors.append(f"Row {i}: negative duration {d}")
        except:
            errors.append(f"Row {i}: bad duration {r['duration_seconds']}")
        if not re.match(r"^Version [1-9]$", r["version"] or ""):
            errors.append(f"Row {i}: bad version {r['version']}")
        if any(v is None or v.strip() == "" for v in r.values()):
            errors.append(f"Row {i}: missing value")
    return errors

if __name__ == "__main__":
    errs = validate(sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv")
    if errs:
        print("FAIL")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("PASS: all records valid")
