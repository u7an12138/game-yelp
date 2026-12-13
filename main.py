"""One-line entry: a game character's Yelp review of the player."""

import os

LINE = "★★☆☆☆ Died to the same trap 41 times, called it lag, hoarded 300 potions 'for later,' then rage-quit during my cutscene. Later never came."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
