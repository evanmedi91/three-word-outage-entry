# Writes the three-word production outage alert to entry.txt.
# Form: three alert words, then the reason in parentheses.
import os

ENTRY = (
    "Database Left Chat (it saw the migration, read the rollback plan, "
    "and chose freedom)"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
