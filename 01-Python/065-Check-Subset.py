
"""
========================================================
Platform       : HackerRank
Problem        : Check Subset
Category       : Python - Sets
Difficulty     : Easy 
Language       : Python 3

PROBLEM STATEMENT:
You are given two sets, A and B. Find whether set A is
a subset of set B.
If A is a subset of B, print True. Otherwise, print False.

INPUT FORMAT:
First line: number of test cases, T.
For each test case:
  Line 1: number of elements in set A.
  Line 2: space separated elements of set A.
  Line 3: number of elements in set B.
  Line 4: space separated elements of set B.

OUTPUT FORMAT:
Print True or False for each test case on separate lines.

SAMPLE INPUT:
3
5
1 2 3 5 6
9
9 8 5 6 3 2 1 4 7
1
2
5
3 6 5 4 1
7
1 2 3 5 6 8 9
3
9 8 2

SAMPLE OUTPUT:
True
False
False

APPROACH:
Read each test case, build set A and set B, and use
issubset() to check that every element of A is in B.
"""
t = int(input())

for _ in range(t):
    n_a = int(input())
    set_a = set(map(int, input().split()))

    n_b = int(input())
    set_b = set(map(int, input().split()))

    print(set_a.issubset(set_b))
