
"""
========================================================
Platform       : HackerRank
Problem        : Triangle Quest
Category       : Python - Math
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
Given a positive integer N, print a numerical triangle
of height N - 1 (1, 22, 333, 4444, ...).
Use only arithmetic operations, a single for loop and
a single print statement. No strings allowed.

INPUT FORMAT:
A single integer N (1 <= N <= 9).

OUTPUT FORMAT:
Print N - 1 lines as shown above.

SAMPLE INPUT:
5

SAMPLE OUTPUT:
1
22
333
4444

APPROACH:
10**i // 9 gives 1, 11, 111, 1111 ...
Multiply it by i to repeat the digit i, i times.

TIME COMPLEXITY  : O(N)
SPACE COMPLEXITY : O(1)
========================================================
"""
