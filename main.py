"""Tiny LIS: length of the longest strictly increasing subsequence.

Reads the single case file in /input and writes one answer per
test case to the matching file in /output.
"""

import os
from bisect import bisect_left


def solve(data):
    # Every token is an integer: T, then per case N and N values.
    numbers = list(map(int, data.split()))
    if not numbers:
        return ""
    answers = []
    pos = 1
    for _ in range(numbers[0]):
        n = numbers[pos]
        pos += 1
        # tails[k] is the smallest possible last value of an
        # increasing subsequence of length k + 1 seen so far.
        # bisect_left keeps it strictly increasing: an equal value
        # replaces its own slot instead of extending the length.
        tails = []
        for value in numbers[pos:pos + n]:
            slot = bisect_left(tails, value)
            if slot == len(tails):
                tails.append(value)
            else:
                tails[slot] = value
        pos += n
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
