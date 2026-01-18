import csv

dict = {}

def addToDict(char, count):
    if char in dict: 
        dict_list = dict[char]
        
        # update amount of users and total friends
        dict_list[0] = dict_list[0] + 1
        dict_list[1] = dict_list[1] + count
        dict[char] = dict_list
    else:
        print(count)
        dict[char] = [1, count] # where index 0 is amount of users and index 1 is total friends

def readDict(char):
    if char in dict:
        dict_list = dict[char]
        print(f"{char} - {dict_list[0]} users, {dict_list[1]} total friends")


with open("friend-count.csv", mode="r") as file:
    csvFile = csv.reader(file)
    next(csvFile)
    for line in csvFile:
        char = line[0][0]
        count = int(line[1])
        addToDict(char, count)

for i in range(65, 91):
    readDict(chr(i))