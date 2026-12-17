"""
Problem: Swap Case
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
Given a string, swap its uppercase and lowercase
letters.
 
Input Format:
A single line containing a string.

Constraints:
0 < len(s) <= 1000

Output Format:
Print the modified string.

Sample Input:
HackerRank.com presents "Pythonist 2".

Sample Output:
hACKERrANK.COM PRESENTS "pYTHONIST 2".
"""

def swap_case(s):
     result = ""
     
     for char in s:
        if char.isupper():
            result = result + char.lower()
        else:
            result = result + char.upper()
     return result

if __name__ == '__main__':
    s = input()
    result = swap_case(s)
    print(result) 
    
