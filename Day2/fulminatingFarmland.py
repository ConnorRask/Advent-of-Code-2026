from fileReader import FileReader

file = list(FileReader.readFile("Day2/instructions.txt"))

sortOrder = {"r": 1, "o": 6, "y": 5, "g": 4, "b": 3, "v": 2}
instructions = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
cur = 1
total = 0

file.sort(key=lambda x: sortOrder[x])

for i in file:
    if instructions[i] <= cur:
        total += 6 - cur + instructions[i]
    else:
        total += instructions[i] - cur
    cur = instructions[i]

print(total)