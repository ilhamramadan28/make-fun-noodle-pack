import os

ENTRY = (
    "Drop a soft-boiled egg with a jammy golden yolk into the broth "
    "and watch it bleed gold through the noodles \u2014 one egg turns "
    "a 30-cent packet into a ramen-bar bowl."
)


def main():
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
