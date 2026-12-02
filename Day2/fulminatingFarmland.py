from fileReader import FileReader

file = list(FileReader.readFile("Day2/instructions.txt"))

instructions = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
cur = 1
total = 0

for i in file:
    if instructions[i] <= cur:
        total += 6 - cur + instructions[i]
    else:
        total += instructions[i] - cur
    cur = instructions[i]

print(total)