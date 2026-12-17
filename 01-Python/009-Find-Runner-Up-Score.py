"""
Problem: Find the Runner-Up Score! 
Platform: HackerRank
Domain: Python - Basic Data Types

Problem Statement:
Given the participants' scores for a university
sports day, find the runner-up score.

The runner-up score is the second-highest
distinct score.

Input Format:
The first line contains an integer n.
The second line contains n space-separated integers.

Constraints:
2 <= n <= 10
-100 <= A[i] <= 100

Output Format:
Print the runner-up score.

Sample Input:
5
2 3 6 6 5

Sample Output:
5

Explanation:
The given scores are [2, 3, 6, 6, 5].
The maximum score is 6.
The second-highest distinct score is 5.
"""

if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())

    # Convert map object into a list
    arr = list(arr)

    # Remove duplicate scores
    arr = list(set(arr))

    # Sort scores in descending order
    arr.sort(reverse=True)

    # Print the second-highest distinct score
    print(arr[1])



    



