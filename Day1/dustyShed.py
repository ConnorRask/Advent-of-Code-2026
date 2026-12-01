from fileReader import FileReader

file = FileReader.readFile("Day1/ids.txt").split("\n")
distribution = {}

for line in file:
    curInt = int(line)
    if curInt in distribution:
        distribution[curInt] += 1
    else:
        distribution[curInt] = 1

lowest = min(distribution.keys(), key = lambda x: distribution[x])
del distribution[lowest]
second = min(distribution.keys(), key = lambda x: distribution[x])
del distribution[second]
third = min(distribution.keys(), key = lambda x: distribution[x])
print(lowest * second * third)