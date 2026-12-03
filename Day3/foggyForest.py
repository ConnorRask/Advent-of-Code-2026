from fileReader import FileReader

file = FileReader.readFile("Day3/forest.txt")
forest = []
squares = 0;

for line in file.split("\n"):
    forest.append(list(line))

for i in range(len(forest)):
    for j in range(len(forest)):
        if forest[i][j] == '#':
            for m in range(1, min(len(forest) - i, len(forest) - j)):
                if (forest[i][j + m] == '#' and forest[i + m][j] == '#' and forest[i + m][j + m] == '#'):
                    squares += 1

print(squares)