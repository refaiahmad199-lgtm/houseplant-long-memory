import os

ENTRY = (
    "Please don't trouble yourself: the saucer has been dry so long "
    "my roots came through the drainage hole to check it personally."
)


def main():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
