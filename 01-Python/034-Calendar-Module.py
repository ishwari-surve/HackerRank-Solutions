"""
Problem: Calendar Module
Platform: HackerRank
Domain: Python - Date and Time

Problem Statement:

You are given a date in MM DD YYYY format.

Your task is to find the day of the week
for the given date and print it in capital letters.

Input Format:
A single line containing the month, day and year,
separated by spaces.

Output Format:
Print the correct weekday in capital letters.

Sample Input:
08 05 2015

Sample Output:
WEDNESDAY

Concepts Used:
- Calendar Module
- Lists
- Indexing
- User Input
- Built-in Functions
"""

import calendar

month,day,year = map(int,input().split())

result =  calendar.weekday(year,month,day)

print(calendar.day_name[result].upper())
