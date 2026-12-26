
"""
Problem Statement:

You are given n words. Some words may repeat. Your task is to:
1. Find the total number of distinct words.
2. Count how many times each distinct word appears.
3. Display the occurrence counts in the order in which the words first appeared.

Input Format:
- The first line contains an integer n, representing the number of words.
- The next n lines each contain one word.

Output Format:
- Print the number of distinct words.
- Print the occurrence count of each distinct word, separated by spaces, in order of first appearance.

Constraints:
- \(1 \leq n \leq 10^5\)
- The sum of the lengths of all words does not exceed \(10^6\).
- All words contain lowercase English letters only.

Sample Input:
4
bcdef
abcdefg
bcde
bcdef

Sample Output:
3
2 1 1
"""
n = int(input())

words = {}

for i in range(n):
    word = input()

    if word in words:
        words[word] += 1
    else:
        words[word] = 1

print(len(words)) 
print(*words.values())
