"""
Problem: Print Function
Platform: HackerRank
Domain: Python - Introduction

Problem Statement:
Given an integer n, print the integers from 1
through n as a single string, without spaces.

Input Format:
The first line contains an integer n.

Constraints:
1 <= n <= 150

Output Format:
Print the integers from 1 through n as a string,
without spaces.

Sample Input:
3

Sample Output:
123
"""

if __name__ == '__main__':
    n = int(input().strip())

    # Print numbers from 1 to n without spaces
    for i in range(1, n + 1):
        print(i, end='')
        
