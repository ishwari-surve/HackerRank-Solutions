"""
# 49. Compress the String!

## Problem Statement

In this task, we would like you to appreciate the usefulness of the `groupby()` function of `itertools`.

You are given a string `S`. Suppose a character `c` occurs consecutively `X` times in the string. Replace these consecutive occurrences of the character `c` with `(X, c)` in the string.

## Input Format

A single line of input consisting of the string `S`.

## Output Format

A single line of output consisting of the modified string.

## Constraints

- All the characters of `S` are integers between 0 and 9.
- `1 ≤ |S| ≤ 10⁴`

## Sample Input

```text
1222311
```

## Sample Output

```text
(1, 1) (3, 2) (1, 3) (2, 1)
```

## Explanation

First, the character `1` occurs only once. It is replaced by `(1, 1)`.

Then, the character `2` occurs three times consecutively. It is replaced by `(3, 2)`.

Next, the character `3` occurs once. It is replaced by `(1, 3)`.

Finally, the character `1` occurs twice consecutively. It is replaced by `(2, 1)`.

Note: There is a single space within each compression and between the compressions.
"""

from itertools import groupby

s = input()

result = []

for key, group in groupby(s):
    count = len(list(group))
    result.append((count, int(key)))

print(*result)
