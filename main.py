"""Fortune in One Breath: writes a single fortune-cookie line to /output/entry.txt.

The fortune is one sentence of wisdom for a person living in 2026:
put the phone down, because the life you keep scrolling past is waiting.
"""
import os

FORTUNE = "Put the phone down \u2014 the life you keep scrolling past is waiting for you."


def main() -> None:
    # The gate requires 1-80 characters of UTF-8 text, one line.
    assert 1 <= len(FORTUNE) <= 80, "fortune must be 1-80 characters"
    assert "\n" not in FORTUNE, "fortune must be a single line"
    output_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(FORTUNE)
    except OSError:
        # Local run fallback: the sandbox always provides /output.
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORTUNE)


if __name__ == "__main__":
    main()
