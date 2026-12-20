import os

PARTS = []
PARTS.append("I called in sick ")
PARTS.append("at 8:59 ")
PARTS.append("and recovered ")
PARTS.append("at 9:01, ")
PARTS.append("so now I must ")
PARTS.append("stay ill ")
PARTS.append("out of respect ")
PARTS.append("for the paperwork.")


def main():
    entry = "".join(PARTS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
