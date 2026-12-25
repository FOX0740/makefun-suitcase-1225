"""One line from a suitcase after the trip."""
import os

TEXT = "You packed three 'just in case' outfits, wore one hoodie all week, then made me haul a snow globe home — and now I'm still unopened by the door."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
