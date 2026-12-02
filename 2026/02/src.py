import re
import sys

l = 0
prev_pos = 1
waypoints = "roygbv"
all_waypoints = {k : 0 for k in waypoints}

def distance(current_index, target_index):
    if current_index >= target_index:
        return len(waypoints)-current_index + target_index
    else:
        return target_index - current_index

with open(sys.argv[1], "r") as f:
    for cur in f.read().strip():
        if cur not in waypoints:
            raise ValueError(f"Invalid character: {cur}")
        
        all_waypoints[cur] += 1


        target = waypoints.index(cur) + 1

        l += distance(prev_pos, target)
        
        prev_pos = target

print("standard distance:", l)

max_l = 0
prev_pos = 1


def furthest_next_waypoint(current):
    if all_waypoints[current]>0:
        all_waypoints[current] -= 1
        return waypoints.index(current) + 1

    current_index = waypoints.index(current)

    for i in range(len(waypoints)):
        next = (current_index - i) % len(waypoints)
        if all_waypoints[waypoints[next]] > 0:
            all_waypoints[waypoints[next]] -= 1
            return next + 1


    return None


while True:
    current = waypoints[prev_pos - 1]

    next = furthest_next_waypoint(current)
    if next is None:
        break
    max_l += distance(prev_pos, next)
    prev_pos = next

print ("max distance:", max_l)