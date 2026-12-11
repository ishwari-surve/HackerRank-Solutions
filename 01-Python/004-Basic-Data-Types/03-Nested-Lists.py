
"""
Problem: Nested Lists
Platform: HackerRank
Domain: Python - Basic Data Types

Problem Statement:
Given the names and grades for each student
in a class, store them in a nested list and
print the names of students having the
second-lowest grade.

If multiple students have the second-lowest
grade, arrange their names alphabetically
and print each name on a new line.

Input Format:
The first line contains an integer N,
the number of students.

The next 2N lines describe each student:
- First line contains the student's name.
- Second line contains the student's grade.

Constraints:
2 <= N <= 5

There will always be one or more students
having the second-lowest grade.

Output Format:
Print the names of students having the
second-lowest grade in alphabetical order.

Sample Input:
5
Harry
37.21
Berry
37.21
Tina
37.2
Akriti
41
Harsh
39

Sample Output:
Berry
Harry
"""
if __name__ == '__main__':
    records = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        records.append([name,score])
    grades = sorted(set(score for name,score in records))
    
    second_lowest = grades[1]

    names = sorted(
        name for name, score in records
        if score == second_lowest
    )

    for name in names:
        print(name)
    


