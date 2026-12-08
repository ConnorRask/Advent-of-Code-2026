from fileReader import FileReader

file = FileReader.readFile("Day8/instructions.txt").split("\n")
seed = file[0].split(" ")[1]
start = int(file[1].split(" ")[2]) + 100000000000000
length = int(file[2].split(" ")[2])

index = 0
chars = 1
while len(seed) < start + length - 1:
    seed += seed[index:index + chars][::-1]
    index += 1
    chars += 1
    print(start - len(seed))

print(seed[start - 1:start + length - 1])