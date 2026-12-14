import os

LINE = (
    "At 11:48 p.m. I asked my AI if I should sleep; "
    "it opened a ticket, assigned it to me, due yesterday."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
