import re
from collections import defaultdict

dimx = 101
dimy = 103
#
seconds = 100

def get_input():
    pattern = 'p=(\d+),(\d+) v=(-?\d+),(-?\d+)'
    robot_pos_vel = []
    with open('day_fourteen_input.txt','r') as f:
        for line in f.readlines():
            px,py,vx,vy = map(int, re.search(pattern, line).groups())
            robot_pos_vel.append(((px,py),(vx,vy)))
    return robot_pos_vel

def get_position(position,velocity,seconds):
    px, py = position
    vx, vy = velocity
    x = (px + vx*seconds) % dimx
    y = (py + vy*seconds) % dimy
    return (x,y)

def get_kwadrant(x,y):
    if x < dimx/2:
        if y < dimy/2:
            return 1
        if y > dimy/2:
            return 3
    if x > dimx/2:
        if y < dimy/2:
            return 2
        if y > dimy/2:
            return 4
    return None

def part_one():
    kwadrants = defaultdict(int)
    robot_pos_vel = get_input()
    for position,velocity in robot_pos_vel:
        x,y = get_position(position,velocity,seconds)
        k = get_kwadrant(x,y)
        if k:
            kwadrants[k] += 1
    return reduce(lambda x,y: x*y, kwadrants.values(), 1)
print part_one()

def pprint(p):

    for row in p:
        print ''.join([str(x) if x else ' ' for x in row])

def tree_like(p):
    for row in p:
        if re.search('\d{9}', ''.join([str(x) if x else ' ' for x in row])):
            return True

    return False

def part_two():
    robot_pos_vel = get_input()
    seconds = 0
    while True:
        seconds += 1
        #_  = raw_input()
        positions = [[0]*dimx for _ in xrange(dimy)]
        for position,velocity in robot_pos_vel:
            x,y = get_position(position,velocity,seconds)
            positions[y][x] += 1
        if tree_like(positions):
            print '\n' * 50
            print seconds

            pprint(positions)
            print
part_two()
