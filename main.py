"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes one line of comedy about Wi-Fi passwords to entry.txt.
Deterministic: the line is a fixed string, so every run produces
byte-identical output.
"""

import os

LINE = "The divorce split everything except the Wi-Fi password, which is still joint custody."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
