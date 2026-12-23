import os

TEXT = (
    "Not a breakdown: I paused at 4½ for the guy who jabs my Close button daily, "
    "so he could spend 30 seconds inside the box he keeps shutting on everyone else."
)


# One line only: the judge reads the whole entry.txt.
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
