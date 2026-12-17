""""
Problem: List Comprehensions
Platform: HackerRank
Domain: Python - Basic Data Types

Problem Statement:
Given three integers x, y, and z representing
the dimensions of a 3D grid, and an integer n,
generate all possible coordinates [i, j, k].

Exclude coordinates where i + j + k == n.

Use list comprehensions instead of multiple loops.

Input Format:
Four integers x, y, z, and n,
each on a separate line.

Output Format:
Print the list of valid coordinates in
lexicographic increasing order.

Sample Input:
1
1
2
3
""""
if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())

  coordinates = [
        [i,j,k]
        for i in range(x+1)
        for j in range(y+1)
        for k in range(z+1)
        if i + j+ k !=n
    ]
    
    print(coordinates)
    
    


