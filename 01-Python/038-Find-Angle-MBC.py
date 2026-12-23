
"""
A
          |\
          | \
          |  \
          |   \
          |    M
          |   / \
      90° |  /   \
          | /     \
          B--------C
           ∠MBC
           
Problem: Find Angle MBC
Platform: HackerRank
Domain: Python - Math

Problem Statement:
ABC is a right-angled triangle with a 90-degree
angle at B. M is the midpoint of the hypotenuse AC.

Given the lengths of AB and BC, calculate
angle MBC in degrees.

Input Format:
The first line contains the length of AB.
The second line contains the length of BC.

Output Format:
Print angle MBC rounded to the nearest integer,
followed by the degree symbol.

Sample Input:
10
10

Sample Output:
45°

Concepts Used:
- Math Module
- Inverse Tangent (atan)
- Radians and Degrees
- Rounding
- Mathematical Operations
"""

import math

AB = int(input())
BC = int(input())

angle = math.atan(AB / BC)

angle = math.degrees(angle)

print(round(angle), chr(176), sep='')
