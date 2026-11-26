import os

ENTRY = (
    "Hide-and-seek was cut after the 1996 final never ended: the seeker "
    "still refuses to concede, and the hider has grandchildren now."
)


def main():
    # Gate check: entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly here rather than be gated out.
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate allows 200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
