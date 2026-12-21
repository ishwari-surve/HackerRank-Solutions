"""
Problem: Collections.Counter()
Platform: HackerRank
Domain: Python - Collections

Problem Statement:

Raghu is a shoe shop owner. His shop contains X
number of shoes.

He has a list containing the size of each shoe.

There are N customers. Each customer provides their
desired shoe size and the amount they are willing to pay.

A customer can purchase a shoe only if the requested
shoe size is available.

Your task is to calculate the total amount of money
earned by Raghu.

Input Format:

The first line contains X, the number of shoes.

The second line contains the available shoe sizes.

The third line contains N, the number of customers.

The next N lines contain the requested shoe size
and the price offered by each customer.

Output Format:
Print the total amount of money earned by Raghu.

Sample Input:
10
2 3 4 5 6 8 7 6 5 18
6
6 55
6 45
6 55
4 40
18 60
10 50

Sample Output:
200
"""
from collections import Counter 

x = int(input())

shoes = list(map(int,input().split()))

count = Counter(shoes)

n = int(input())

total = 0

for i in range(n):
    size, price = map(int, input().split())

    if count[size] > 0:
        total = total + price
        count[size] = count[size] - 1

print(total)
