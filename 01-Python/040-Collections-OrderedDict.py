
"""
Problem: Collections.OrderedDict()
Platform: HackerRank
Domain: Python - Collections

Problem Statement:

You are given a list of N items purchased from a
supermarket. Each item has an item name and a price.

Your task is to calculate the total net price for
each item.

If an item appears multiple times, add its prices
together.

Print each item name and its total net price in
the order of its first occurrence.

Input Format:
The first line contains the number of items, N.
The next N lines contain an item name and its price.

Output Format:
Print each item name and its total net price
in the order of its first occurrence.

Sample Input:
9
BANANA FRIES 12
POTATO CHIPS 30
APPLE JUICE 10
CANDY 5
APPLE JUICE 10
CANDY 5
CANDY 5
CANDY 5
POTATO CHIPS 30

Sample Output:
BANANA FRIES 12
POTATO CHIPS 60
APPLE JUICE 20
CANDY 20

Concepts Used:
- OrderedDict
- Dictionaries
- For Loop
- If-Else Statements
- String rsplit()
- Dictionary Membership Checking
"""

from collections import OrderedDict

n = int(input())

items = OrderedDict()

for i in range(n):
    data = input().split()

    name = " ".join(data[:-1])

    price = int(data[-1])

    if name in items:
        items[name] = items[name] + price
    else:
        items[name] = price

for name, price in items.items():
    print(name, price)
