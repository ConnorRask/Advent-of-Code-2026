from fileReader import FileReader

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

buttons = FileReader.readFile("Day5/buttons.txt").split(" ")

num = 0
save1 = 0
save2 = 0
options = set()
options.add(0)

for button1 in buttons:
    save1 = pressButton(num, button1)
    options.add(save1)

    for button2 in buttons:
        save2 = pressButton(save1, button2)
        options.add(save2)

        for button3 in buttons:
            options.add(pressButton(save2, button3))

print(sum(options))
