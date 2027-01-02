
"""
========================================================
Platform       : HackerRank
Problem        : The Captain's Room
Category       : Python - Sets
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
A hotel has a list of room numbers. Each family room
number appears K times, and the Captain's room number
appears only once. Find the Captain's room number.

INPUT FORMAT:
First line: integer K, the size of each group.
Second line: the unordered room number list.

OUTPUT FORMAT:
Print the Captain's room number.

SAMPLE INPUT:
5
1 2 3 6 5 4 4 2 5 3 6 1 6 5 3 2 4 1 2 5 1 4 3 6 8 4 3 1 5 6 2

SAMPLE OUTPUT:
8

APPROACH:
sum(list) = K * F + C and sum(set) = F + C, so
C = (K * sum(set) - sum(list)) / (K - 1).
"""

k = int(input())

rooms = list(map(int,input().split()))

unique = set(rooms)

sum_unique = sum(unique)
sum_all = sum(rooms)

captain = (k * sum_unique - sum_all) // (k - 1)

print(captain)
