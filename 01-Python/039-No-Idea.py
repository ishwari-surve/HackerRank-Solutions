
"""
Problem: No Idea!
Platform: HackerRank
Domain: Python - Sets

Problem Statement:

You are given an array of n integers and two sets,
A and B, each containing m integers.

Your initial happiness is 0.

For every integer in the array:
- If the integer is present in set A, add 1 to happiness.
- If the integer is present in set B, subtract 1 from happiness.
- Otherwise, happiness remains unchanged.

Calculate and print the final happiness.

Input Format:
The first line contains two integers n and m.
The second line contains n integers representing the array.
The third line contains m integers representing set A.
The fourth line contains m integers representing set B.

Output Format:
Print the final happiness as a single integer.

Sample Input:
3 2
1 5 3
3 1
5 7

Sample Output:
1

Concepts Used:
- Python Sets
- Lists
- For Loop
- If-Elif Statements
- Membership Operator (in)
- Basic Arithmetic Operations
"""

n, m = map(int, input().split())

array = list(map(int, input().split()))

A = set(map(int, input().split()))
B = set(map(int, input().split()))

happiness = 0

for num in array:
    if num in A:
        happiness = happiness + 1
    elif num in B:
        happiness = happiness - 1

print(happiness)
