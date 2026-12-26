
"""
Problem 45: itertools.combinations_with_replacement()

Platform: HackerRank
Domain: Python - Itertools

Problem Statement:

You are given a string S and an integer k.

Your task is to print all possible combinations of
length k from the string S.

A character can be repeated more than once in a
combination.

The combinations must be printed in
lexicographical (alphabetical) order.

Input Format:

A single line containing the string S and integer k,
separated by a space.

Output Format:

Print all possible combinations with replacement
on separate lines.

Sample Input:

HACK 2

Sample Output:

AA
AC
AH
AK
CC
CH
CK
HH
HK
KK

Concepts Used:

- Python Itertools
- combinations_with_replacement()
- sorted()
- String
- Loops
- join()
"""

from itertools import combinations_with_replacement

s, k = input().split()

s = sorted(s)  
k = int(k)

result = combinations_with_replacement(s, k)

for i in result:
    print("".join(i)) 
