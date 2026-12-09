# Wi-Fi Password Punchline

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/sw897636-web/wifi-password-punchline-20261209/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/sw897636-web/wifi-password-punchline-20261209/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One-line comedy about Wi-Fi passwords, built for the [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078) on [make.fun](https://make.fun).

## The entry

> The divorce split everything except the Wi-Fi password, which is still joint custody.

85 characters, one line, one sentence. The setup reads like a divorce settlement; the snap lands on the last two words, when custody law gets applied to a router credential.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints the path. The output is deterministic: run it twice into two different directories and the files are byte-identical, with no trailing newline.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — a static copy of the submitted line
- `LICENSE` — MIT
