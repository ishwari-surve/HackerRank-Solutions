
"""
Problem: itertools.permutations()
Platform: HackerRank
Domain: Python - Itertools

Problem Statement:

You are given a string S and an integer k.

Print all possible permutations of size k of the
string S in lexicographically sorted order.

Input Format:
A single line containing the space-separated string S
and integer k.

Constraints:
0 < k <= len(S)

The string contains only uppercase English letters.

Output Format:
Print each permutation on a separate line.

Sample Input:
HACK 2

Sample Output:
AC
AH
AK
CA
CH
CK
HA
HC
HK
KA
KC
KH
"""

from itertools import permutations

S, k = input().split()

result = permutations(sorted(S),int(k))

for i in result:
    print("".join(i))
