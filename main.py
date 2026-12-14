import os

ENTRY = "My alarm and I had a disagreement. It wanted 6 AM. I wanted justice. Justice won."
LIMIT = 120


def validate(entry):
    if not entry.strip():
        raise ValueError("entry is empty")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit is {LIMIT}")
    return entry


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
