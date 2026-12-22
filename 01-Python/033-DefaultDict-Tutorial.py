"""
Problem: DefaultDict Tutorial
Platform: HackerRank
Domain: Python - Collections

Problem Statement:

You are given two groups of words, Group A and Group B.

Group A contains N words, and Group B contains M words.
Words in Group A may appear more than once.

For each word in Group B, find all the positions
where that word appears in Group A.

If the word does not appear in Group A, print -1.

Note:
Positions start from 1.

Input Format:
The first line contains two integers N and M.

The next N lines contain words belonging to Group A.

The next M lines contain words belonging to Group B.

Output Format:
For each word in Group B, print all its
1-based positions in Group A, separated by spaces.

If the word is not found, print -1.

Sample Input:
5 2
a
a
b
a
b
a
b

Sample Output:
1 2 4
3 5

Concepts Used:
- defaultdict
- Lists
- Dictionary
- For loops
- Conditional statements
"""

from collections import defaultdict

n,m = map(int,input().split())

a = defaultdict(list)

for i in range(n):
    word = input()
    a [word].append(i + 1)
    
for i in range(m):
    word = input()
    
    if word in a:
        print(*a[word])
    else:
        print(-1)
