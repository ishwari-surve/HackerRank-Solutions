
"""
Problem: Alphabet Rangoli
Platform: HackerRank
Domain: Python - Strings

Problem Statement:

You are given an integer N. Your task is to print an
alphabet rangoli of size N.

The center of the rangoli has the first alphabet letter,
'a', and the boundary has the Nth alphabet letter
(in alphabetical order).

Function Description:
Complete the print_rangoli function.

Parameter:
- size: An integer representing the size of the rangoli.

Returns:
A single string made up of each line of the rangoli,
separated by newline characters (\n).

Input Format:
Only one line of input containing size, the size
of the rangoli.

Constraints:
0 < size < 27

Output Format:
Print the alphabet rangoli design.

Sample Input:
5

Sample Output:
--------e--------
------e-d-e------
----e-d-c-d-e----
--e-d-c-b-c-d-e--
e-d-c-b-a-b-c-d-e
--e-d-c-b-c-d-e--
----e-d-c-d-e----
------e-d-e------
--------e--------
"""


def print_rangoli(size):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    width = 4 * size - 3
    lines = []

    for i in range(2 * size - 1):
        level = min(i, 2 * size - 2 - i)

        letters = []

        for j in range(level + 1):
            letters.append(alphabet[size - 1 - j])

        for j in range(level - 1, -1, -1):
            letters.append(alphabet[size - 1 - j])

        pattern = "-".join(letters)
        lines.append(pattern.center(width, "-"))

    print("\n".join(lines))


if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)

