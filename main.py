import os

LINE = (
    "Death Cab for Cutie's 'Transatlanticism' — eight minutes long, and I "
    "still restart it on the last train for 'I need you so much closer,' "
    "one earbud out so I don't miss my stop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
