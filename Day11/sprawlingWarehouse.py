from fileReader import FileReader

acc = 2026
for line in FileReader.readFile("Day11/instructions.txt").split("\n"):
    cur = line.split(" ")
    change = False
    if "if" in cur:
        if cur[-2] == "<" and acc < int(cur[-1]):
            change = True
        elif cur[-2] == ">" and acc > int(cur[-1]):
            change = True
    else:
        change = True

    if change:
        if cur[3] == "+":
            acc += int(cur[4])
        else:
            acc = int(cur[2]) - acc

print(acc)