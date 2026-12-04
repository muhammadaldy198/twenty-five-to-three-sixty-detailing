"""Write the one-line money plan to /output/entry.txt."""

# One line: the $25 split, the price, the week target, the fallback.
# Deterministic: the same text on every run, no network, no input.
import os

PLAN = (
    "Today spend $20 on a bucket, soap, microfibers and tire shine, "
    "$5 on flyers: detail 6 cars at $60 in driveways this week for $360; "
    "if fewer than 2 book by day 2, knock doors offering $35 express washes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
