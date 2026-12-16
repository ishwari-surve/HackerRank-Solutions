"""
Problem: What's Your Name?
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
Given the first name and last name of a person,
print the following sentence:
n
Hello firstname lastname! You just delved into python.

Input Format:
The first line contains the first name.
The second line contains the last name.

Output Format:
Print the required greeting using the given names.

Sample Input:
Ross
Taylor

Sample Output:
Hello Ross Taylor! You just delved into python.
"""

#
# Complete the 'print_full_name' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING first
#  2. STRING last
#

def print_full_name(first, last):
     print(f"Hello {first} {last}! You just delved into python.")

if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)
