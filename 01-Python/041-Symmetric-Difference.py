
"""
Problem: Symmetric Difference
Platform: HackerRank
Domain: Python - Sets

Problem Statement:

You are given two sets of integers, M and N.

Find the symmetric difference between the two sets.

Symmetric difference contains elements that are
present in either M or N, but not in both.

Input Format:
The first line contains the size of set M.
The second line contains the elements of set M.
The third line contains the size of set N.
The fourth line contains the elements of set N.

Output Format:
Print the symmetric difference elements in
ascending order, one element per line.

Sample Input:
4
2 4 5 9
4
2 4 11 12

Sample Output:
5
9
11
12

Concepts Used:
- Python Sets
- Set Symmetric Difference
- Set Operator (^)
- Sorting
- For Loop
"""

m = int(input())
M = set(map(int, input().split()))

n = int(input())
N = set(map(int, input().split()))

result = M ^ N

for num in sorted(result):
    print(num)
