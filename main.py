"""Entry for the make.fun bounty "Your Houseplant Writes Your Performance Review".

Writes exactly one performance review (at most 280 characters, including
one rating) to /output/entry.txt.
"""

import os

LINE = "Q4 review: Watered me twice, both times whispering 'sorry, sorry' like I caught him cheating. Turns me toward the sun only when guests come. Talks to me solely about his ex. Rating: 2/5 leaves \u2014 one leaf is pity, the other is for not owning a cat."


def main() -> None:
    assert len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
