import os

LINE = (
    "I asked my AI for a lullaby at 2:47 a.m.; it sent 14 slides on sleep "
    "hygiene and booked a follow-up to review my dreams."
)


def main():
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
    assert "\n" not in LINE and "  " not in LINE, "line must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
