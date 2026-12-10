from fileReader import FileReader
import math

def getShortestPath(x, y, length = 0):
    global areas
    if areas[y][x] == '#':
        return math.inf
    if areas[y][x] == 'S':
        return length
    if not (x,y) in visited:
        visited.append((x,y))
        return min(getShortestPath(x + 1, y, length + 1), 
                    getShortestPath(x - 1, y, length + 1), 
                    getShortestPath(x, y + 1, length + 1), 
                    getShortestPath(x, y - 1, length + 1))
    return math.inf

areas = []
visited = []

curAdd = 0
mult = 1
for line in FileReader.readLines("Day10/instructions.txt"):
    if len(line) == 1:
        for x in range(len(areas[0])):
            for y in range(len(areas)):
                if areas[y][x] == '@':
                    curAdd += getShortestPath(x, y)
                    
        mult *= curAdd
        curAdd = 0
        areas = []
        visited = []
    else:
        toAdd = list(line)
        toAdd.remove("\n")
        areas.append(toAdd)

print(mult)