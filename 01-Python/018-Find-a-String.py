"""
Problem: Find a String
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
Given an original string and a substring,
count how many times the substring occurs
in the original string.

Overlapping occurrences must also be counted.
String matching is case-sensitive.

Input Format:
The first line contains the original string.
The second line contains the substring.

Output Format:
Print the total number of occurrences.

Sample Input:
ABCDCDC
CDC

Sample Output:
2
""" 

def count_substring(string, sub_string):
    length = len(string)
    count = 0
    
    for i in range(len(string)):
        check = string[i:i + len(sub_string)]
        if check == sub_string:
            count = count + 1
    return count

if __name__ == '__main__':
    string = input().strip()
    sub_string = input().strip()
    
    count = count_substring(string, sub_string)
    print(count)



