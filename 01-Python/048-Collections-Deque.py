
"""
# 48. Collections.deque()

## Problem Statement

A deque (double-ended queue) is a data structure that allows you to add and remove elements from both ends.

Perform the following operations on an empty deque:

- `append x`: Add element `x` to the right side of the deque.
- `appendleft x`: Add element `x` to the left side of the deque.
- `pop`: Remove the rightmost element.
- `popleft`: Remove the leftmost element.

After performing all the operations, print the elements of the deque separated by spaces.

## Input Format

- The first line contains an integer `N`, the number of operations.
- The next `N` lines contain the space-separated names of methods and their values.

## Constraints

`0 < N < 100`

## Output Format

Print the space-separated elements of deque `d`.

## Sample Input

```text
6
append 1
append 2
append 3
appendleft 4
pop
popleft
```

## Sample Output

```text
1 2
```

## Explanation

Initially, the deque is empty.

1. `append 1` → `[1]`
2. `append 2` → `[1, 2]`
3. `append 3` → `[1, 2, 3]`
4. `appendleft 4` → `[4, 1, 2, 3]`
5. `pop` → `[4, 1, 2]`
6. `popleft` → `[1, 2]`

Final deque: `[1, 2]`

"""

from collections import deque

n = int(input())

d = deque()

for i in range(n):
    command = input().split()
    
    if command[0] == "append":
        d.append(command[1])
        
    elif command[0] == "appendleft":
        d.appendleft(command[1])
        
    elif command[0] == "pop":
        d.pop()
        
    elif command[0] == "popleft":
        d.popleft()
        
print(*d)
        
