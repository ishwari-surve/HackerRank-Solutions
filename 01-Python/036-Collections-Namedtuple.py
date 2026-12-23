
"""
Problem: Collections.namedtuple()
Platform: HackerRank
Domain: Python - Collections

Problem Statement:

You are given a spreadsheet containing student details
such as ID, MARKS, NAME and CLASS.

Calculate the average marks of all students.

The column names can appear in any order.
Use namedtuple to access the student details
through their column names.

Input Format:
The first line contains N, the number of students.

The second line contains the column names in any order.

The next N lines contain the student details
according to the given column order.

Output Format:
Print the average marks of all students,
corrected to 2 decimal places.

Sample Input:
5
ID MARKS NAME CLASS
1 97 Raymond 7
2 50 Steven 4
3 91 Adrian 9
4 72 Stewart 5
5 80 Peter 6

Sample Output:
78.00

Concepts Used:
- namedtuple
- Collections Module
- Lists
- For Loop
- Attribute Access
- Average Calculation
- String Formatting
"""

from collections import namedtuple

n = int(input())
columns = input().split()

Student = namedtuple('Student',columns)

total = 0

for i in range(n):
    data = input().split()
    
    student = Student(*data)
    total = total + int(student.MARKS)
    
average = total / n

print("{:.2f}".format(average))
    
