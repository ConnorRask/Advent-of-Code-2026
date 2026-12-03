from fileReader import FileReader

file = FileReader.readFile("Day3/forest.txt")
forest = []
squares = 0;

for line in file.split("\n"):
    forest.append(list(line))

for i in range(len(forest)):
    for j in range(len(forest)):
        if forest[i][j] == '#':
            for m in range(1, len(forest)):
                for n in range(m):
                    if i + m - n < len(forest) and j + n < len(forest) and i + m - 2 * n < len(forest) and 0 <= i + m - 2 * n and j + m < len(forest) and i - n >= 0 and j + m - n < len(forest):
                        if (forest[i + m - n][j + n] == '#' and forest[i + m - 2 * n][j + m] == '#') and forest[i - n][j + m - n] == '#':
                            squares += 1

print(squares)