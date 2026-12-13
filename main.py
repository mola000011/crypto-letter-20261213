"""Write the letter a friend needs after their first crypto mistake.

Stdlib-only entry: writes the exact 482-character letter, with no
trailing newline, to /output/entry.txt and reads it back to verify.
"""

import os

TEXT = "Dear friend, that trade doesn't make you foolish; it makes you new, and new is survivable. I know the stomach-drop of watching money leave faster than pride can follow. Keep this: never risk an amount whose loss would make you lie to yourself about why you bought. Write the reason down before the next buy, size it so a bad day is tuition, not rent, and walk away while the lesson is still yours. You are not behind. You are early, with a scar that will save you more than it cost."


def main():
    assert 1 <= len(TEXT) <= 700
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == TEXT


if __name__ == "__main__":
    main()
