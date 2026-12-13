
"""
Problem: Lists
Platform: HackerRank
Domain: Python - Basic Data Types

Problem Statement:
You are given an empty list and N commands.
Perform the given operations on the list.

Commands:
1. insert i e: Insert integer e at position i.
2. print: Print the list.
3. remove e: Delete the first occurrence of e.
4. append e: Add integer e at the end.
5. sort: Sort the list.
6. pop: Remove the last element.
7. reverse: Reverse the list.

Input Format:
The first line contains an integer N,
the number of commands.

The next N lines contain one command each.

Output Format:
For every print command, print the list
on a new line.

Sample Input:
12
insert 0 5
insert 1 10
insert 0 6
print
remove 6
append 9
append 1
sort
print
pop
reverse
print

Sample Output:
[6, 5, 10]
[1, 5, 9, 10]
[9, 5, 1]
"""

if __name__ == '__main__':
    my_list = []
    N = int(input())
    for i in range(N):
        command = input().split()

        if command[0] == 'insert':
            my_list.insert(int(command[1]),int(command[2]))

        elif command[0] == 'print':
            print(my_list)

        elif command[0] == 'remove':
            my_list.remove(int(command[1]))

        elif command[0] == 'append':
            my_list.append(int(command[1]))
            
        elif command[0] == 'sort':
            my_list.sort()
            
        elif command[0] == 'pop':
            my_list.pop()
            
        elif command[0] == 'reverse':
            my_list.reverse()


