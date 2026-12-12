"""Tiny LIS: length of the longest strictly increasing subsequence.

Reads the single case file in /input and writes one answer per
test case to the matching file in /output.
"""

import os
from bisect import bisect_left


def solve(data):
    # Walk the integers once with an iterator: T, then per case
    # N followed by its N values, no slicing or index bookkeeping.
    numbers = iter(map(int, data.split()))
    answers = []
    for _ in range(next(numbers, 0)):
        # tails[k] is the smallest possible last value of an
        # increasing subsequence of length k + 1 seen so far.
        # bisect_left keeps it strictly increasing: an equal value
        # replaces its own slot instead of extending the length,
        # so 7 7 7 7 7 correctly gives 1, never 5.
        tails = []
        for _ in range(next(numbers)):
            value = next(numbers)
            slot = bisect_left(tails, value)
            if slot == len(tails):
                tails.append(value)
            else:
                tails[slot] = value
        answers.append(str(len(tails)))
    return "\n".join(answers)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        answer = solve(handle.read())
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(answer + "\n")


if __name__ == "__main__":
    main()
