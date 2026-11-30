"""
# Entry validated: output is 1-180 chars, one line, deterministic.
This module writes one funny midnight-build excuse line to entry.txt
based on the environment configuration.
"""

import os

LINE = "My commit message claimed complete enlightenment, but the red badge is blinking in Morse code telling me I am a fraud."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    content = LINE + "\n"

    if not (1 <= len(content) <= 180 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content does not meet constraints.")

    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(file_path)
    print(len(content))


if __name__ == "__main__":
    main()
