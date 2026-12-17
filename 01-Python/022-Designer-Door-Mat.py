
"""
Problem: Designer Door Mat
Platform: HackerRank
Domain: Python - Strings

Problem Statement:

Mr. Vincent works in a door mat manufacturing company.
He designed a new door mat with the following specifications:

1. The mat size must be N x M, where N is an odd natural number
   and M is 3 times N.
2. The design must have 'WELCOME' written in the center.
3. The pattern should use only '.', '|' and '-' characters.

Input Format:
A single line containing two space-separated values N and M.

Constraints:
5 < N < 101
15 < M < 303

Output Format:
Print the desired door mat design.

Sample Input:
9 27

Sample Output:
------------.|.------------
---------.|..|..|.---------
------.|..|..|..|..|.------
---.|..|..|..|..|..|..|.---
----------WELCOME----------
---.|..|..|..|..|..|..|.---
------.|..|..|..|..|.------
---------.|..|..|.---------
------------.|.------------
"""

# Enter your code here. Read input from STDIN. Print output to STDOUT


if __name__ == '__main__':
    n, m = map(int, input().split())

   
    for i in range(n // 2):
        pattern = '.|.' * (2 * i + 1)
        print(pattern.center(m, '-'))

   
    print('WELCOME'.center(m, '-'))

    
    for i in range(n // 2 - 1, -1, -1):
        pattern = '.|.' * (2 * i + 1)
        print(pattern.center(m, '-'))
