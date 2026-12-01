from fileReader import FileReader

file = FileReader.readFile("Day1/ids.txt").split("\n")
distribution = {}

for line in file:
    curInt = int(line)
    if curInt in distribution:
        distribution[curInt] += 1
    else:
        distribution[curInt] = 1

highest = max(distribution.keys(), key = lambda x: distribution[x])
distribution[highest] = 0
second = max(distribution.keys(), key = lambda x: distribution[x])
distribution[second] = 0
third = max(distribution.keys(), key = lambda x: distribution[x])
print(highest * second * third)