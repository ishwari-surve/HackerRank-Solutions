
"""
Problem: String Validators
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
Given a string, check whether it contains:
1. Alphanumeric characters
2. Alphabetical characters
3. Digits
4. Lowercase characters
5. Uppercase characters

Input Format:
A single line containing a string.

Output Format:
Print five lines containing True or False
for each of the five conditions.

Sample Input:
qA2

Sample Output:
True
True
True
True
True
"""

if __name__ == '__main__':
    s = input()

    for char in s:
        if char.isalnum():
            print(True)
            break
    else:
        print(False)

    for char in s:
        if char.isalpha():
            print(True)
            break
    else:
        print(False)

    for char in s:
        if char.isdigit():
            print(True)
            break
    else:
        print(False)

    for char in s:
        if char.islower():
            print(True)
            break
    else:
        print(False)

    for char in s:
        if char.isupper():
            print(True)
            break
    else:
        print(False)

