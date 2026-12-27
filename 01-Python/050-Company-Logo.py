"""
# 50. Company Logo

## Problem Statement

A newly opened multinational brand has decided to base its company logo on the three most common characters in the company name.

Given a string `S`, which is the company name in lowercase letters, your task is to find the top three most common characters in the string.

- Print the three most common characters along with their occurrence count.
- Sort in descending order of occurrence count.
- If the occurrence count is the same, sort the characters in alphabetical order.

## Input Format

A single line of input containing the string `S`.

## Constraints

- `3 < len(S) ≤ 10⁴`
- `S` has at least 3 distinct characters.

## Output Format

Print the three most common characters along with their occurrence count, each on a separate line.

Sort the output in descending order of occurrence count.

If the occurrence count is the same, sort the characters in alphabetical order.

## Sample Input 0

```text
aabbbccde
```

## Sample Output 0

```text
b 3
a 2
c 2
```

## Explanation 0

Here, `b` occurs 3 times. It is printed first.

Both `a` and `c` occur 2 times, so `a` is printed before `c` because it comes earlier in the alphabet.

**Note:** The string `S` has at least 3 distinct characters.
"""

from collections import Counter

if __name__ == '__main__':
    s = input()

    count = Counter(s)

    result = sorted(count.items(), key=lambda x: (-x[1], x[0]))

    for char, frequency in result[:3]:
        print(char, frequency)
