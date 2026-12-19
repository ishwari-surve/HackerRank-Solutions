"""
Problem: The Minion Game
Platform: HackerRank
Domain: Python - Strings

Problem Statement:

Kevin and Stuart want to play the Minion Game.

Both players are given the same string S.

Stuart makes words starting with consonants.

Kevin makes words starting with vowels (A, E, I, O, U).

Both players can make substrings using the letters of S.

A player gets 1 point for every occurrence of
their substring in the original string.

Your task is to determine the winner and their score.

Input Format:
A single line containing the string S.
The string contains only uppercase English letters.

Constraints:
0 < len(S) <= 10^6

Output Format:
Print the winner's name and score, separated by a space.
If both players have the same score, print Draw.

Sample Input:
BANANA

Sample Output:
Stuart 12
"""


def minion_game(string):
    kevin = 0
    stuart = 0

    vowels = "AEIOU"

    for i in range(len(string)):
        points = len(string) - i

        if string[i] in vowels:
            kevin = kevin + points
        else:
            stuart = stuart + points

    if kevin > stuart:
        print("Kevin", kevin)
    elif stuart > kevin:
        print("Stuart", stuart)
    else:
        print("Draw")


if __name__ == '__main__':
    s = input()
    minion_game(s)

