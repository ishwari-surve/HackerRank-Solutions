
"""
Problem: Merge the Tools!
Platform: HackerRank
Domain: Python - Strings

Problem Statement:

Consider a string S of length n and an integer k,
where k is a factor of n.

Divide S into n/k substrings, each containing k
consecutive characters.

For each substring:

Remove repeated occurrences of characters.

Keep only the first occurrence of each character.

Maintain the original order of characters.

Print each resulting substring on a new line.

Input Format:
The first line contains a single string S.
The second line contains an integer k.

Constraints:
1 <= n <= 10^4
1 <= k <= n
n is a multiple of k.

Output Format:
Print each modified substring on a new line.

Sample Input:
AABCAADA
3

Sample Output:
AB
CA
DA
"""


def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        substring = string[i:i+k]

        result = ""

        for char in substring:
            if char not in result:
                result = result + char

        print(result)


if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)

