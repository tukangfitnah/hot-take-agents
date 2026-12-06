import os

HOT_TAKE = "AI coding agents didn't remove the bottleneck, they moved it to code review, where a human now rubber-stamps thousands of lines nobody read."

HEDGING_WORDS = ["maybe", "perhaps", "possibly", "might", "could", "seems"]


def check_take(text):
    # Satu titik di akhir dan tidak ada titik lain: memastikan teks benar-benar satu kalimat utuh.
    if not 1 <= len(text) <= 199:
        raise ValueError("hot take must be 1-199 characters")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("hot take must be exactly one sentence")
    lowered = text.lower()
    for word in HEDGING_WORDS:
        if word in lowered:
            raise ValueError("hot take must not contain hedging words")
    if "code review" not in lowered:
        raise ValueError("hot take must mention code review")


def main():
    check_take(HOT_TAKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(HOT_TAKE + "\n")
    print(f"Wrote {len(HOT_TAKE)} characters to {path}")


if __name__ == "__main__":
    main()
