import os

ENTRY = 'My alarm and I had a disagreement. It wanted 6 AM. I wanted justice. Justice won.'
LIMIT = 120

def main():
    if not ENTRY.strip():
        raise ValueError("entry is empty")
    if len(ENTRY) > LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {LIMIT}")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
