import re
items = {}
with open("input.txt", "r") as f:
    for line in f.readlines():
        if line.strip() not in items.keys():
            items[line.strip()] = 1
        items[line.strip()] += 1


max_items = sorted(items.items(), key=lambda x: x[1], reverse=True)        
print(int(max_items[0][0])*int(max_items[1][0])*int(max_items[2][0]))

print(int(max_items[-1][0])*int(max_items[-2][0])*int(max_items[-3][0]))
