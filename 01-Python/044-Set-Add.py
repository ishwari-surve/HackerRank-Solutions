
"""
Problem 44: Set .add()

Platform: HackerRank
Domain: Python - Sets

Problem Statement:

Rupal has a collection of N country stamps. Some
country names may appear more than once.

Your task is to find the total number of distinct
countries represented in her stamp collection.

Use a set to store only unique country names.

Input Format:

The first line contains an integer N, representing
the total number of country stamps.

The next N lines contain the name of the country
where each stamp is from.

Output Format:

Print the total number of distinct countries.

Sample Input:

7
UK
China
USA
France
New Zealand
UK
France

Sample Output:

5

Explanation:

There are 7 country stamps, but UK and France
appear more than once.

Therefore, the total number of distinct countries is 5.

Concepts Used:

- Python Sets
- set()
- add()
- len()
- Loops
- Removing Duplicate Values
"""
n = int(input())

countries = set()

for i in range(n):
    country = input()
    countries.add(country)

print(len(countries))
