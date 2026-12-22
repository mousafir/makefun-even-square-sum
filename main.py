"""Sum the squares of the even integers on one line — make.fun even-square-sum task.

Reads every case the grader puts in /input (<id>.in) and writes the answer for it
to /output (<id>.out), as RULES.txt requires: make.fun's grader mounts the case
files, not stdin.
"""

import os

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(data: bytes) -> int:
    total = 0
    for token in data.split():
        value = int(token)
        if value % 2 == 0:
            total += value * value
    return total


def main() -> None:
    for name in os.listdir(IN_DIR):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(IN_DIR, name), "rb") as handle:
            data = handle.read()
        answer = str(solve(data)).encode("ascii") + b"\n"
        with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as handle:
            handle.write(answer)


if __name__ == "__main__":
    main()
