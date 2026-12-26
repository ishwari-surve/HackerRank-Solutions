
"""
Problem Statement:

You are given a non-empty set s and N commands to execute on it.

The commands can be:
- pop: Removes an arbitrary element from the set.
- remove x: Removes element x from the set. Raises a KeyError if the element does not exist.
- discard x: Removes element x if it exists. Does not raise an error if the element is absent.
After executing all commands, print the sum of the remaining elements in the set.

Input Format:
1. The first line contains integer n, the number of elements in the set.
2. The second line contains n space-separated integers.
3. The third line contains integer N, the number of commands.
4. The next N lines contain the commands.
Constraints:
- \(0 < n < 20\)
- \(0 < N < 20\)
- Set elements are non-negative integers less than or equal to 9.
Output Format:

Print the sum of the elements remaining in the set.

Sample Input:
9
1 2 3 4 5 6 7 8 9
10
pop
remove 9
discard 9
discard 8
remove 7
pop
discard 6
remove 5
pop
discard 5

Sample Output:
4
"""

n = int(input())
s = set(map(int, input().split()))

N = int(input())

for i in range(N):
    command = input().split()

    if command[0] == "pop":
        s.remove(min(s))

    elif command[0] == "remove":
        s.remove(int(command[1]))

    elif command[0] == "discard":
        s.discard(int(command[1]))

print(sum(s))
