"""
# 60. Integers Come In All Sizes

## Problem Statement

Integers in Python can be as big as the bytes in your machine's memory. There is no limit in size as there is in other programming languages.

As we know, the result of `aᵇ` grows really fast with increasing `b`.

Let's do some calculations on very large integers.

## Task

Read four numbers, `a`, `b`, `c`, and `d`, and print the result of:

`aᵇ + cᵈ`

## Input Format

Integers `a`, `b`, `c`, and `d` are given on four separate lines, respectively.

## Constraints

- `1 ≤ a ≤ 1000`
- `1 ≤ b ≤ 1000`
- `1 ≤ c ≤ 1000`
- `1 ≤ d ≤ 1000`

## Output Format

Print the result of `aᵇ + cᵈ` on one line.

## Sample Input

```text id="q8m1x4"
9
29
7
27
```

## Sample Output

```text id="v3n6k2"
47101944909608608369201743232
```

**Note:** This result is bigger than `2⁶³ − 1`. Hence, it won't fit in the `long long` integer of C++ or a 64-bit integer.
"""
