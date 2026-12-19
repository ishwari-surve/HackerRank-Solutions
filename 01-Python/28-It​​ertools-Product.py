
"""
Problem: itertools.product()
Platform: HackerRank
Domain: Python - Itertools

Problem Statement:

You are given two lists, A and B.

Your task is to calculate their Cartesian product (A x B).

The Cartesian product contains all possible pairs
where the first element comes from A and the second
element comes from B.

Input Format:
The first line contains space-separated elements of list A.
The second line contains space-separated elements of list B.

Constraints:
0 < len(A) < 30
0 < len(B) < 30

Both lists contain no duplicate integer elements.

Output Format:
Print the space-separated tuples of the Cartesian product.

Sample Input:
1 2
3 4

Sample Output:
(1, 3) (1, 4) (2, 3) (2, 4)
"""


from itertools import product

if __name__ == '__main__':
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))

    result = product(A, B)

    print(*result)

