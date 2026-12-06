from fileReader import FileReader

links = FileReader.readFile("Day6/instructions.txt").split("\n")

adjacency = {}

def getConnections(node, times, prevNode = -1):
    global adjacency
    ans = set()
    if times == 1:
        ans.add(node)
        return ans
    for i in adjacency[node]:
        if prevNode == -1 or i != prevNode:
            ans.update(getConnections(i, times - 1, node))

    return ans

def findMiddle(node1, node2, length):
    return getConnections(node1, length // 2 + 1).intersection(getConnections(node2, length // 2 + 1)).pop()

for link in links:
    l = link.split("-")
    if not int(l[0]) in adjacency.keys():
        adjacency[int(l[0])] = []
    for i in l[1].split(","):

        adjacency[int(l[0])].append(int(i))
        if (int(i)) in adjacency.keys():
            adjacency[int(i)].append(int(l[0]))
        else:
            adjacency[int(i)] = [int(l[0])]

corner = -1
for node in adjacency.keys():
    if len(adjacency[node]) == 2:
        corner = node
        break

order = [corner]
prevNode = corner
curNode = adjacency[corner][0]

while len(adjacency[curNode]) > 2:
    order.append(curNode)
    for i in adjacency[curNode]:
        if len(adjacency[i]) != 4 and i != prevNode:
            prevNode, curNode = curNode, i
            break;

order.append(curNode)

length = len(order)
middle1 = order[length // 2]

corner1 = -1
corner2 = -1
for node in adjacency.keys():
    if len(adjacency[node]) == 2 and not node in order:
        corner1 = node
        break

for node in adjacency.keys():
    if len(adjacency[node]) == 2 and not node in order and node != corner1:
        corner2 = node
        break

print(findMiddle(findMiddle(corner1, corner2, length), order[length // 2], length))