import re
import sys

map = []

with open(sys.argv[1], "r") as f:
    for line in f.readlines():
        map.append([char for char in line.strip()])

def checkSquare(i, j, n, r):
# i line, j char
# from map[i][j] check if there is a square large n, rotated by r
    if i+n>=len(map):
        return False
    if j+n >= len(map[i]):
        return False

    corners = [ #clockwise order
        map[i][j+r],
        map[i+r][j+n],
        map[i+n][j+n-r],
        map[i+n-r][j]
    ]

    return all(corner == '#' for corner in corners)

total = 0

for i in range(len(map)):
    for j in range(len(map[i])):
        for n in range(1, len(map)-max(i,j)):
            for r in range(0, n):
                if checkSquare(i, j, n, r):
                    total += 1
                    print(f"Found square of size {n} at ({i},{j}), rotated by {r}")

print(f"Total squares found: {total}")
