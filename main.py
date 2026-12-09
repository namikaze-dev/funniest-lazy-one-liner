"""A lazy truce, told as a one-liner.

Some people fight their chores every morning. This one made peace
with them instead. The list gets a quiet home on the fridge door,
its owner gets a quiet home on the couch, and both sides keep
their distance. Nobody nags, nobody moves, and everybody wins
by doing absolutely nothing at all.
"""

# The entry itself: one lazy line about a peaceful truce with chores.
TEXT = "My to-do list and I have an agreement: it stays on the fridge, I stay on the couch, and neither of us bothers the other."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
