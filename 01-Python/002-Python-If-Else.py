"""
====================================================
Platform       : HackerRank
Problem        : Python If-Else
Category       : Python - Introduction
Difficulty     : Easy

PROBLEM STATEMENT:
Given a positive integer n, perform the following
conditional actions:

1. If n is odd, print Weird.
2. If n is even and between 2 and 5 (inclusive),
   print Not Weird.
3. If n is even and between 6 and 20 (inclusive),
   print Weird.
4. If n is even and greater than 20,
   print Not Weird.

INPUT FORMAT:
A single line containing a positive integer n.

OUTPUT FORMAT:
Print Weird if the number is weird.
Otherwise, print Not Weird.

APPROACH:
Use if, elif and else conditional statements
along with the modulus operator.

TIME COMPLEXITY  : O(1)
SPACE COMPLEXITY : O(1)
====================================================
"""

if __name__ == '__main__':
    n = int(input().strip())

    if n % 2 != 0:
        print("Weird")

    elif 2 <= n <= 5:
        print("Not Weird")

    elif 6 <= n <= 20:
        print("Weird")

    else:
        print("Not Weird")
