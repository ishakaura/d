# Unequal grid (jagged array)
grid = [
    [1, 2, 3],
    [4, 5],
    [6],
    [7, 8, 9, 10]
]

# Printing the grid
for row in grid:
    for item in row:
        print(item, end=" ")
    print()