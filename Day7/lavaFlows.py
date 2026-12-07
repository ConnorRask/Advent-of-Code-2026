from fileReader import FileReader

knownLocations = {}
offsetLocations = {}
betweenLocations = {}

for line in FileReader.readFile("Day7/instructions.txt").split("\n"):
    if "at" in line:
        l = line.split(" ")
        coords = l[-1].split(",")
        knownLocations[l[0]] = [int(coords[0]), int(coords[1])]
    elif "between" in line:
        l = line.split(" ")
        betweenLocations[l[0]] = [l[3], l[5]]
    else:
        l = line.split(" ")
        coords = l[2].split(",")
        offsetLocations[l[0]] = [int(coords[0]), int(coords[1]), l[-1]]

def getLocation(location):
    if location in knownLocations.keys():
        return knownLocations[location]
    elif location in offsetLocations.keys():
        other = getLocation(offsetLocations[location][2])
        return [other[0] + offsetLocations[location][0], other[1] + offsetLocations[location][1]]
    else:
        place1 = getLocation(betweenLocations[location][0])
        place2 = getLocation(betweenLocations[location][1])
        return [(place1[0] + place2[0]) // 2, (place1[1] + place2[1]) // 2]

print(getLocation("SHOVEL"))