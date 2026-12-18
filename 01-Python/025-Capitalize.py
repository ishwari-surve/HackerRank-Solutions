
"""
Problem: Capitalize!
Platform: HackerRank
Domain: Python - Strings

Problem Statement:

You are given a full name. Your task is to capitalize
the name appropriately.

The first character of each word should be capitalized.
All remaining characters should remain unchanged.

Input Format:
A single line containing the full name.

Constraints:
0 < len(S) < 1000
The string consists of alphanumeric characters and spaces.

Output Format:
Print the capitalized string.

Sample Input:
chris alan

Sample Output:
Chris Alan
"""

def solve(s):
    words = s.split(" ")
    result = []

    for word in words:
        if word != "":
            result.append(word[0].upper() + word[1:])
        else:
            result.append("")

    return " ".join(result)
