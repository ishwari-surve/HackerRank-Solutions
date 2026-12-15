
"""
========================================================
Platform       : HackerRank
Problem        : Python: Division
Category       : Python - Introduction
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
Given two integers a and b, print:
1. Integer division (a // b).
2. Float division (a / b).

INPUT FORMAT:
First line contains integer a.
Second line contains integer b.

OUTPUT FORMAT:
Print the two division results on separate lines.

SAMPLE INPUT:
4
3

SAMPLE OUTPUT:
1
1.3333333333333333

APPROACH:
Use // for floor division and / for float division.

TIME COMPLEXITY  : O(1)
SPACE COMPLEXITY : O(1)
========================================================
"""

if __name__ == '__main__':

    a = int(input().strip())
    b = int(input().strip())

    print(a // b)
    print(a / b)
