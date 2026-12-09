
"""
========================================================
Platform       : HackerRank
Problem        : Arithmetic Operators
Category       : Python - Introduction
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
Given two integers a and b, print:
1. Sum of the two numbers.
2. Difference (first - second).
3. Product of the two numbers.

INPUT FORMAT:
First line contains integer a.
Second line contains integer b.

CONSTRAINTS:
1 <= a, b <= 10^10

OUTPUT FORMAT:
Print sum, difference and product
on three separate lines.

SAMPLE INPUT:
3
2

SAMPLE OUTPUT:
5
1
6

APPROACH:
Use Python arithmetic operators:
+ for addition
- for subtraction
* for multiplication

TIME COMPLEXITY  : O(1)
SPACE COMPLEXITY : O(1)
========================================================
"""

if __name__ == '__main__':

    a = int(input().strip())
    b = int(input().strip())

    print(a + b)
    print(a - b)
    print(a * b)
