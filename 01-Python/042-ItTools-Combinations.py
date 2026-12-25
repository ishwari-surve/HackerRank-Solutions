
"""
Problem: itertools.combinations()
Platform: HackerRank
Domain: Python - Itertools

Problem Statement:

You are given a string S and an integer k.

Print all possible combinations of the string
with lengths ranging from 1 to k.

The combinations must be printed in
lexicographical order.

Input Format:
A single line containing a string S and an
integer k separated by a space.

Output Format:
Print all combinations on separate lines.

Sample Input:
HACK 2

Sample Output:
A
C
H
K
AC
AH
AK
CH
CK
HK

Concepts Used:
- Python Itertools
- combinations()
- sorted()
- String
- For Loop
- join()
"""

from itertools import combinations

s, k = input().split()
s = sorted(s)
k = int(k)

for i in range(1,k + 1):
    result = combinations(s,i)
    
    for j in result:
        print("".join(j))
