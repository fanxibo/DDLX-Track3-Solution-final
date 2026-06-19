import argparse
import json
import os
import zipfile

REQUIRED_KEYS = [
    "Bounding boxes",
    "Visible forgery traces",
    "Classification result",
]


def validate_box(box):
    return (
        isinstance(box, list)
        and len(box) == 4
        and all(isinstance(v, (int, float)) for v in box)
        and all(1 <= int(v) <= 1000 for v in box)
    )


def validate_prediction(name, data):
    errors = []

    for key in REQUIRED_KEYS:
        if key not in data:
            errors.append(f"missing key: {key}")

    if errors:
        return errors

    cls = data["Classification result"]
    if cls not in ("fake", "real"):
        errors.append("Classification result must be 'fake' or 'real'")

    boxes = data["Bounding boxes"]
    if boxes != "None":
        if not isinstance(boxes, list):
            errors.append("Bounding boxes must be 'None' or a list of boxes")
        else:
            for idx, box in enumerate(boxes):
                if not validate_box(box):
                    errors.append(f"invalid box at index {idx}: {box}")

    traces = data["Visible forgery traces"]
    if not isinstance(traces, str) or not traces.strip():
        errors.append("Visible forgery traces must be a non-empty string")

    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_path")
    args = parser.parse_args()

    if not os.path.exists(args.zip_path):
        raise FileNotFoundError(args.zip_path)

    total = 0
    bad = 0

    with zipfile.ZipFile(args.zip_path, "r") as zf:
        names = [n for n in zf.namelist() if n.endswith(".json")]
        if not names:
            raise ValueError("No JSON files found in the zip archive.")

        for name in names:
            total += 1
            if not name.startswith("json/"):
                print(f"[BAD] {name}: JSON file is not under json/ directory")
                bad += 1
                continue

            try:
                data = json.loads(zf.read(name).decode("utf-8"))
            except Exception as e:
                print(f"[BAD] {name}: cannot parse JSON: {e}")
                bad += 1
                continue

            errors = validate_prediction(name, data)
            if errors:
                print(f"[BAD] {name}: {'; '.join(errors)}")
                bad += 1

    if bad:
        raise SystemExit(f"Validation failed: {bad}/{total} files have errors.")

    print(f"Validation passed: {total} JSON files checked.")


if __name__ == "__main__":
    main()
