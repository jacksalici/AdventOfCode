import re
value = 50
counter_std = 0
counter_x43 = 0
with open("example.txt", "r") as f:
    for line in f.readlines():
        direction, distance = re.match(r'([LR])(\d+)', line).groups()
        print(direction, distance)
        moving = int(distance) if direction == 'R' else -int(distance)


        counter_x43 += int(distance) // 100
        counter_x43 += 0 >= (value+moving) % 100 or (value+moving) % 100 >= 99
        
        value = (value+moving)%100
        counter_std += value == 0
        print(value, counter_std, counter_x43)
        

print(counter_std)
print(counter_x43+counter_std)