
"""
Problem: Time Delta
Platform: HackerRank
Domain: Python - Date and Time

Problem Statement:

You are given two timestamps that may belong to
different time zones.

Calculate the absolute difference between the
two timestamps in seconds.

Input Format:
The first line contains T, the number of test cases.

Each test case contains two timestamps.

Output Format:
Print the absolute time difference in seconds
for each test case.

Sample Input:
2
Sun 10 May 2015 13:54:36 -0700
Sun 10 May 2015 13:54:36 -0000
Sat 02 May 2015 19:54:36 +0530
Fri 01 May 2015 13:54:36 -0000

Sample Output:
25200
88200

Concepts Used:

datetime Module

strptime()

Time Zone Conversion

Date and Time Difference

total_seconds()

abs() Function
"""

import math
import os
import random
import re
import sys
import datetime

def time_delta(t1, t2):
    time1 = datetime.datetime.strptime(t1, "%a %d %b %Y %H:%M:%S %z")
    time2 = datetime.datetime.strptime(t2, "%a %d %b %Y %H:%M:%S %z")

    difference = abs(time1 - time2)

    seconds = int(difference.total_seconds())

    return str(seconds)


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input())

    for t_itr in range(t):
        t1 = input()
        t2 = input()

        delta = time_delta(t1, t2)

        fptr.write(delta + '\n')

    fptr.close()
