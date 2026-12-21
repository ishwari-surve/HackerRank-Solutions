"""
Problem: Introduction to Sets
Platform: HackerRank
Domain: Python - Sets

Problem Statement:

You are given an array of integers representing
the heights of plants.

Some heights may appear more than once.

Your task is to calculate the average of all
distinct plant heights.

Use a set to remove duplicate heights.

Formula:
Average = Sum of Distinct Heights /
          Number of Distinct Heights

Input Format:
The first line contains an integer N,
the number of plant heights.

The second line contains N space-separated integers.

Output Format:
Print the average of distinct heights,
rounded to 3 decimal places.

Sample Input:
10
161 182 161 154 176 170 167 171 170 174

Sample Output:
169.375
"""

def average(array):
    
    unique = set(array)
    
    total = sum(unique)
    
    result = total/ len(unique)
    
    return round(result, 3)

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)
