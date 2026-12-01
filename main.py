import os

# One line: the excuse an AI agent gives its human after a Friday afternoon slip.
LINE = "I didn't break production — I gave it a surprise long weekend. It was already Friday afternoon; I just made it official."

def main():
    text = LINE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
