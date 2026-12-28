
"""
# 52. Piling Up!

## Problem Statement

There is a horizontal row of `n` cubes. The length of each cube is given.

You need to create a new vertical pile of cubes. The new pile should follow these directions: if cube `j` is on top of cube `i`, then:

`sideLength[j] ≤ sideLength[i]`

When stacking the cubes, you can only pick up either the leftmost or the rightmost cube each time.

Print `Yes` if it is possible to stack the cubes. Otherwise, print `No`.

## Example

**blocks = [1, 2, 3, 8, 7]**

Result: `No`

After choosing the rightmost element, 7, choose the leftmost element, 1.

After that, the choices are 2 and 8. These are both larger than the top block of size 1.

**blocks = [1, 2, 3, 7, 8]**

Result: `Yes`

Choose blocks from right to left in order to successfully stack the blocks.

## Input Format

The first line contains a single integer `T`, the number of test cases.

For each test case, there are 2 lines:

- The first line of each test case contains `n`, the number of cubes.
- The second line contains `n` space-separated integers, denoting the side lengths of each cube in that order.

## Constraints

- `1 ≤ T ≤ 5`
- `1 ≤ n ≤ 10⁵`
- `1 ≤ sideLength < 2³¹`

## Output Format

For each test case, output a single line containing either `Yes` or `No`.

## Sample Input

```text
2
6
4 3 2 1 3 4
3
1 3 2
```

## Sample Output

```text
Yes
No
```
"""

from collections import deque

t = int(input())

for i in range(t):
    n = int(input())
    blocks = deque(map(int, input().split()))

    top = float('inf')
    possible = True

    while blocks:

        if blocks[0] >= blocks[-1]:
            current = blocks.popleft()
        else:
            current = blocks.pop()

        if current > top:
            possible = False
            break

        top = current

    if possible:
        print("Yes")
    else:
        print("No")
