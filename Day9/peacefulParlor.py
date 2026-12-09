from fileReader import FileReader

file = FileReader.readFile("Day9/instructions.txt").split("\n")
mainboard = []

for line in file:
    mainboard.append(list(line))

changes = 1

def getKnownEdges(x, y):
    global mainboard
    edges = set(["left", "right", "up", "down"])
    removeLeft = set(['#', '|', '7', 'J'])
    removeRight = set(['#', '|', 'F', 'L'])
    removeUp = set(['#', '-', 'L', 'J'])
    removeDown = set(['#', '-', 'F', '7'])

    keepEdges = set()

    if x == 0 or mainboard[y][x - 1] in removeLeft:
        edges.remove("left")
    elif mainboard[y][x - 1] != '.':
        keepEdges.add("left")
    if x == len(mainboard[0]) - 1 or mainboard[y][x + 1] in removeRight:
        edges.remove("right")
    elif mainboard[y][x + 1] != '.':
        keepEdges.add("right")
    if y == 0 or mainboard[y - 1][x] in removeUp:
        edges.remove("up")
    elif mainboard[y - 1][x] != '.':
        keepEdges.add("up")
    if y == len(mainboard) - 1 or mainboard[y + 1][x] in removeDown:
        edges.remove("down")
    elif mainboard[y + 1][x] != '.':
        keepEdges.add("down")

    if len(keepEdges) == 2:
        return keepEdges
    
    return edges

while changes > 0:
    changes = 0
    for i in range(len(mainboard[0])):
        for j in range(len(mainboard)):
            if (mainboard[j][i] == '.'):
                edges = getKnownEdges(i, j)
                if len(edges) == 2:
                    options = ["|", "-", "F", "7", "L", "J"]
                    if "down" in edges:
                        if "-" in options: options.remove("-")
                        if "L" in options: options.remove("L")
                        if "J" in options: options.remove("J")
                    if "up" in edges:
                        if "-" in edges: options.remove("-")
                        if "F" in options: options.remove("F")
                        if "7" in options: options.remove("7")
                    if "left" in edges:
                        if "|" in options: options.remove("|")
                        if "F" in options: options.remove("F")
                        if "L" in options: options.remove("L")
                    if "right" in edges:
                        if "|" in options: options.remove("|")
                        if "7" in options: options.remove("7")
                        if "J" in options: options.remove("J")

                    mainboard[j][i] = options.pop()
                    changes += 1

microseconds = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
time = 0

for i in range(len(mainboard[0])):
    for j in range(len(mainboard)):
        positionFactor = 1 + i * 1000 + j
        time += positionFactor * microseconds[mainboard[j][i]]

print(time)