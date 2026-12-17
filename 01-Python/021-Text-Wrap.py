"""
Problem: Text Wrap
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
You are given a string S and a width W.

Your task is to wrap the string into a paragraph
of width W.

Function Description:
Complete the wrap function.

Parameters:
- string: A long string.
- max_width: The maximum width of each line.

Returns:
A single string with newline characters (\n)
where the line breaks should be.

Input Format:
- The first line contains a string.
- The second line contains the maximum width.

Constraints:
0 < len(string) < 1000
0 < max_width < len(string)

Output Format:
Print the wrapped string.

Sample Input:
ABCDEFGHIJKLIMNOQRSTUVWXYZ
4

Sample Output:
ABCD
EFGH
IJKL
IMNO
QRST
UVWX
YZ
"""

import textwrap

def wrap(string, max_width):
    
    result = textwrap.fill(string,max_width)
    return result

if __name__ == '__main__':
    string, max_width = input(), int(input())
    result = wrap(string, max_width)
    print(result)
