
"""
Problem: String Split and Join
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
You are given a string. Split the string
on a space delimiter and join the words
using a hyphen.

Input Format:
The input contains a single line consisting
of space-separated words.

Output Format:
Print the resulting string after joining
the words using hyphens.

Sample Input:
this is a string

Sample Output:
this-is-a-string
"""
def split_and_join(line):
    words = line.split(" ")
    result = "-".join(words)
    return result

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)
