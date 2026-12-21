import os

LINE = "I heard my alarm perfectly — in my dream I was presenting to the board, so I muted it, called it a fire drill, and got applauded for staying calm."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "line.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
