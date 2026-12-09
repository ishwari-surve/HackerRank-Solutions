
"""
========================================================
Platform       : HackerRank
Problem        : Loops
Category       : Python - Introduction
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
Given an integer n, for all non-negative integers i
where i < n, print the square of each integer.

INPUT FORMAT:
A single line containing integer n.

CONSTRAINTS:
1 <= n <= 20

OUTPUT FORMAT:
Print n lines, one corresponding to each i.

SAMPLE INPUT:
5

SAMPLE OUTPUT:
0
1
4
9
16

APPROACH:
Use a for loop with range(n) to generate numbers
from 0 to n-1. Calculate each square using ** 2.

TIME COMPLEXITY  : O(n)
SPACE COMPLEXITY : O(1) auxiliary space
========================================================
"""

if __name__ == '__main__':

    n = int(input().strip())

    for i in range(n):
        print(i ** 2)

