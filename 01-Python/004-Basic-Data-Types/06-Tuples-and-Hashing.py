
"""
Problem: Tuples
Platform: HackerRank
Domain: Python - Basic Data Types
Language: Python 2

Problem Statement:
Given an integer n and n space-separated
integers, create a tuple containing those
integers.

Calculate and print the hash value of the tuple.

Input Format:
The first line contains an integer n.
The second line contains n space-separated integers.

Output Format:
Print the result of hash(t).

Sample Input:
2
1 2

Sample Output:
3713081631934410656
"""

n = int(raw_input())

integer_list = map(int, raw_input().split())

t = tuple(integer_list)

print(hash(t))


