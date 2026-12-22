"""
Problem: Exceptions
Platform: HackerRank
Domain: Python - Errors and Exceptions

Problem Statement:

You are given two values, a and b.

Perform integer division of a by b and print the result.

Handle the following exceptions:

1. ZeroDivisionError:
   Occurs when the second value is zero.

2. ValueError:
   Occurs when the input cannot be converted into an integer.

Print the error message in the format:
Error Code: error_message

Input Format:
The first line contains T, the number of test cases.

The next T lines contain two space-separated values a and b.

Output Format:
Print the result of integer division.
If a ZeroDivisionError or ValueError occurs,
print the corresponding error message.

Sample Input:
3
1 0
2 $
3 1

Sample Output:
Error Code: integer division or modulo by zero
Error Code: invalid literal for int() with base 10: '$'
3

Concepts Used:
- Exception Handling
- try and except
- ZeroDivisionError
- ValueError
- Integer Conversion
- For Loop
"""

t = int(input())

for i in range(t):
    try:
        a, b = input().split()

        result = int(a) // int(b)

        print(result)

    except ZeroDivisionError as e:
        print("Error Code:", e)

    except ValueError as e:
        print("Error Code:", e)
