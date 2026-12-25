
"""
Problem 43: Incorrect Regex

Platform: HackerRank
Domain: Python - Errors and Exceptions

Problem Statement:

You are given T test cases. Each test case contains a
string S representing a regular expression (regex).

Your task is to check whether each given regex is valid
or invalid.

If the regex is valid, print True.
If the regex is invalid, print False.

Input Format:

The first line contains an integer T, representing the
number of test cases.

The next T lines contain the regex strings.

Output Format:

Print True or False for each test case.

Sample Input:

2
.+
.+

Sample Output:

True
False

Concepts Used:

Regular Expressions

re module

re.compile()

try-except

Exception Handling
"""

import re

t = int(input())

for i in range(t):
    s = input()

    try:
        if re.search(r'(?<!\\)[*+?]\+', s):
            print(False)
        else:
            re.compile(s)
            print(True)

    except Exception:
        print(False)
