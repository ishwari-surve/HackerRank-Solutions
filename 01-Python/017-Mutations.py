"""
Problem: Mutations
Platform: HackerRank
Domain: Python - Strings

Problem Statement:
Given a string, a position and a character,
replace the character at the given position
with the new character.

Input Format:
The first line contains a string.
The second line contains a position and character.

Output Format:
Print the modified string.

Sample Input:
abracadabra
5 k

Sample Output:
abrackdabra
"""

def mutate_string(string, position, character):
    partone = string[:position]
    parttwo = character
    partthree = string[position + 1:]

    result = partone + parttwo + partthree

    return result


if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)

