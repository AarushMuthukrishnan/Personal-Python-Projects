import time
import random

print("Welcome to Word Search Solver!")
# Doesn't actaully load . Just for fun
print("Loading...")
time.sleep(random.randint(1,5))

print("Enter your word search puzzle and press enter for the next row. Include a space between each letter. Press enter twice to stop inputing.")
grid = []
while True:
    while True:
        ipt = input("Enter Row: ")
        if ipt == '':
            break
        ipt = ipt.split(" ")
        if ipt != "":
            isGood = True
            for i in ipt:
                if (not i.isalpha() or len(i) > 1 or len(i) < 1) and i != " ":
                    print("Please enter only letters with spaces between each one!")
                    isGood = False
            if isGood:
                break
    if ipt == "" and len(grid) > 0:
        break
    elif ipt == "" and len(grid) == 0:
        print("Word search cannot be empty!")
    else:
        grid.append(ipt)
# Check grid
'''
for i in range(0, len(grid)):
    for j in range(0, len(grid[i])):
        print(grid[i][j], end=" ")
    print()
'''
words = []
print("Enter the words that need to be found. Press enter twice to stop inputing.")
while True:
    while True:
        word = input("Enter Word: ")
        valid = True
        if word in words:
            valid = False
        for i in word:
            if not i.isalpha():
                print("Please enter a word!")
                valid = False
                break
        if valid:
            break
    if word != '':
        words.append(word)
    if word == '' and len(words) > 0:
        break
    elif word == '' and len(words) == 0:
        print("Word list cannot be empty!")


#Check words
'''
for i in words:
    print(i)
'''
gridcopy = []
for i in grid:
    part = []
    for j in i:
        part.append(j)
    gridcopy.append(part)
#Algorithm
count = 1
legend = []
for y in range(0, len(grid)):
    for x in range(0, len(grid[y])):
        #print(grid[y][x])
        #print("------------------------------")
        #Up
        word = str(grid[y][x])
        cx = [x]
        cy = [y]

        #print("Up")
        for y2 in range(y-1, -1, -1):
            #print(x, y2)
            word += str(grid[y2][x])
            cx.append(x)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Down
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Down")
        for y2 in range(y+1, len(grid)):
            #print(x, y2)
            word += str(grid[y2][x])
            cx.append(x)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Left
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Left")
        for x2 in range(x-1, -1, -1):
            #print(x2, y)
            word += str(grid[y][x2])
            cx.append(x2)
            cy.append(y)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Right
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Right")
        for x2 in range(x+1, len(grid[y])):
            #print(x2, y)
            word += str(grid[y][x2])
            cx.append(x2)
            cy.append(y)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Up Left
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Up Left")
        x2 = x
        y2 = y
        while True:
            if x2 < 1 or y2 < 1:
                break
            x2 -= 1
            y2 -= 1
            #print(x2, y2)
            word += str(grid[y2][x2])
            cx.append(x2)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Up Right
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Up Right")
        x2 = x
        y2 = y
        while True:
            if x2 > len(grid[y]) - 2 or y2 < 1:
                break
            x2 += 1
            y2 -= 1
            #print(x2, y2)
            word += str(grid[y2][x2])
            cx.append(x2)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Down Left
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Down Left")
        x2 = x
        y2 = y
        while True:
            if x2 < 1 or y2 > len(grid) - 2:
                break
            x2 -= 1
            y2 += 1
            #print(x2, y2)
            word += str(grid[y2][x2])
            cx.append(x2)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            #print(word)
        #print()

        #Down Right
        word = str(grid[y][x])
        cx = [x]
        cy = [y]
        #print("Down Right")
        x2 = x
        y2 = y
        while True:
            if x2 > len(grid[y]) - 2 or y2 > len(grid) - 2:
                break
            x2 += 1
            y2 += 1
            #print(x2, y2)
            word += str(grid[y2][x2])
            cx.append(x2)
            cy.append(y2)
            if word in words:
                for i in range(0,len(cx)):
                    if str(gridcopy[cy[i]][cx[i]]).isalpha():
                        gridcopy[cy[i]][cx[i]] = count
                    else:
                        gridcopy[cy[i]][cx[i]] = str(gridcopy[cy[i]][cx[i]]) + str(count)
                legend.append(word)
                words.remove(word)
                count += 1
            ##print(word)
        #print()

for a in gridcopy:
    for b in a:
        print(b, end=" ")
    print()
print()

print("Legend:")
for a in range(0, len(legend)):
    print(f"{a+1}: {legend[a]}")
print()
print("Multiple numbers in one space mean there were multiple words using that space")
print()
try: 
    if len(words) > 1 or words[0] != '':
        print("We could not find these words:")
        for word in words:
            print(word)
except:
    pass