from fileReader import FileReader
from sys import setrecursionlimit

def addNum(curNum, button):
    return curNum * 10 + int(button[1])

def multiply(curNum, button):
    return curNum * int(button[2:-1])

def divide(curNum, button):
    return curNum // int(button[2:-1])

def replace(curNum, button):
    return int(str(curNum).replace(str(button[1]), str(button[-2])))

def octal(curNum):
    return int(oct(curNum)[2:])

def backspace(curNum):
    return curNum // 10

def pressButton(curNum, button):
    if len(button) == 3:
        return addNum(curNum, button)
    elif button[1] == "*":
        return multiply(curNum, button)
    elif button[1] == "/":
        return divide(curNum, button)
    elif button[2] == "-":
        return replace(curNum, button)
    elif button[1] == "o":
        return octal(curNum)
    else:
        return backspace(curNum)

setrecursionlimit(10000)
ans = set()
total = 0
    
def applyButtons(num, buttons):
    global ans
    global total
    if num > 9999 or num in ans:
        return set()

    ans.add(num)
    total += num

    for button in buttons:
        applyButtons(pressButton(num, button), buttons)

buttons = FileReader.readFile("Day5/buttons.txt").split(" ")
applyButtons(0, buttons)
print(total)
