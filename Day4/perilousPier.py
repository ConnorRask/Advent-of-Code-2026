from fileReader import FileReader;

barcodes = FileReader.readFile("Day4/barcodes.txt").split("\n")
total = 0

for barcode in barcodes:
    bestCost = len(barcode)
    for cost in range(len(barcode) - 1, 0, -1):
        works = True
        chars = []
        for m in range(len(barcode)):
            if m % cost >= len(chars):
                chars.append(barcode[m])
            elif chars[m % cost] == "?":
                chars[m % cost] = barcode[m]
            if barcode[m] != "?" and chars[m % cost] != barcode[m]:
                works = False
                break;
        if works:
            bestCost = cost
    total += bestCost

print(total)