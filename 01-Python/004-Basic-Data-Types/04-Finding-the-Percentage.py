
"""
Problem: Finding the Percentage
Platform: HackerRank
Domain: Python - Basic Data Types

Problem Statement:
The provided code reads a dictionary containing
key/value pairs of student names and their marks.

Calculate the average marks of the student whose
name is provided as query_name.

Display the average correct to 2 decimal places.

Input Format:
The first line contains an integer n,
the number of students.

The next n lines contain the student's name
and marks separated by spaces.

The final line contains query_name.

Constraints:
2 <= n <= 10
0 <= marks[i] <= 100
Length of marks arrays = 3

Output Format:
Print the average marks of the queried student,
correct to 2 decimal places.

Sample Input:
3
Krishna 67 68 69
Arjun 70 98 63
Malika 52 56 60
Malika

Sample Output:
56.00
"""

if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()

total = sum(student_marks[query_name])
    
average = total / len(student_marks[query_name])

print(f"{average:.2f}")
    

    

