"""
========================================================
Platform       : HackerRank
Problem        : Write a Function  
Category       : Python - Introduction
Difficulty     : Easy
Language       : Python 3

PROBLEM STATEMENT:
Given a year, determine whether it is a leap year.

Return True if it is a leap year.
Otherwise, return False.

LEAP YEAR CONDITIONS:
1. Divisible by 400 -> Leap year.
2. Divisible by 100 -> Not a leap year.
3. Divisible by 4   -> Leap year.
4. Otherwise       -> Not a leap year.

INPUT FORMAT:
A single integer representing the year.

OUTPUT FORMAT:
Return a Boolean value (True or False).

SAMPLE INPUT:
1990

SAMPLE OUTPUT:
False

APPROACH:
Use the modulus operator and conditional
statements to check leap-year conditions.

TIME COMPLEXITY  : O(1)
SPACE COMPLEXITY : O(1)
========================================================
"""

def is_leap(year):

    leap = False

    if year % 400 == 0:
        leap = True

    elif year % 100 == 0:
        leap = False

    elif year % 4 == 0:
        leap = True

    return leap


if __name__ == '__main__':
    year = int(input().strip())
    print(is_leap(year))
