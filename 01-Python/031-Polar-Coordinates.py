
"""
Problem: Polar Coordinates
Platform: HackerRank
Domain: Python - Math

Problem Statement:

You are given a complex number z.

Your task is to convert the complex number into
polar coordinates.

Calculate and print:

The modulus (r), which represents the distance
from the origin.

The phase (φ), which represents the angle
in radians.

Input Format:
A single line containing a valid complex number z.

Output Format:
Print two lines:

The first line contains the modulus (r).

The second line contains the phase (φ).

Sample Input:
1+2j

Sample Output:
2.23606797749979
1.1071487177940904
"""


import cmath

z = complex(input())

print(abs(z))
print(cmath.phase(z))

