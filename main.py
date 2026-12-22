"""The houseplant reviews its manager."""

LINE = (
    "Review: waters me every 9 days, talks to me only when guests visit, yet "
    "I produced 3 new leaves. Promote the fern; I am doing his job too."
)


def review():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(review())
