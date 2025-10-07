import itertools

def get_input():
    warehouse = []
    moves = ''
    with open('day_fifteen_input.txt','r') as f:
        while True:
            line = f.readline()
            if line.strip():
                warehouse.append([c for c in line.strip()])
            else:
                while True:
                    line = f.readline()
                    if line:
                        moves += line.strip()
                    else:
                        return warehouse, moves

def pprint(warehouse):
    for x, row in enumerate(warehouse):
        print ('%2d' % x) + ' '+ ''.join(row)

key = {'^':(-1,0), '>':(0,1), 'v':(1,0), '<':(0,-1)}

def move(robot, direction, warehouse):
    ep = robot
    d = key[direction]
    while True:
        ep = ep[0]+d[0], ep[1]+d[1]
        if warehouse[ep[0]][ep[1]] =='#':
            return robot, warehouse
        if warehouse[ep[0]][ep[1]] == '.':
            warehouse[ep[0]][ep[1]] = 'O'
            warehouse[robot[0]][robot[1]] = '.'
            new_robot = robot[0]+d[0], robot[1]+d[1]
            warehouse[new_robot[0]][new_robot[1]] = '@'
            return new_robot, warehouse
            
        
def GPS(x,y):
    return 100*x + y
def part_one():
    warehouse, moves = get_input()
    robot = None
    GPS_sum = 0
    for x,line in enumerate(warehouse):
        for y,c in enumerate(line):
            if c == '@':
                robot = (x,y)
    for m in moves:
        robot, warehouse = move(robot, m, warehouse)
    for x,row in enumerate(warehouse):
        for y,c in enumerate(row):
            if warehouse[x][y] == 'O':
                GPS_sum += GPS(x,y)
    return GPS_sum

def debug_game():
    warehouse,_ = get_input()
    robot = None
    for x,line in enumerate(warehouse):
        for y,c in enumerate(line):
            if c == '@':
                robot = (x,y)
    while True:
        pprint(warehouse)
        m = raw_input()
        if m in '<>v^':
            robot, warehouse = move(robot, m, warehouse)

def can_move2(robot, m, warehouse):
    d = key[m]
    x,y = robot[0]+d[0], robot[1]+d[1]
    front = warehouse[x][y]
    if front == '.':
        return True
    if front == '#':
        return False
    if m in '^v':
        if front == '[':
            return can_move2((x,y), m, warehouse) and can_move2((x,y+1), m, warehouse)
        if front == ']':
            return can_move2((x,y), m, warehouse) and can_move2((x,y-1), m, warehouse)
    return can_move2((x,y), m, warehouse)
    
def move_self(robot, x,y , warehouse):
    warehouse[x][y] = warehouse[robot[0]][robot[1]]
    warehouse[robot[0]][robot[1]] = '.'
    return (x,y), warehouse
    
def move2(robot, m, warehouse):
    d = key[m]
    x,y = robot[0]+d[0], robot[1]+d[1]
    front = warehouse[x][y]
    if front == '.':
        return move_self(robot,x,y,warehouse)
    if front == '#':
        pprint(warehouse)
        raise Exception("this is impossible")
    if m in '^v':
        move2((x,y), m, warehouse)
        if front == '[':
            move2((x,y+1), m, warehouse)
            return move_self(robot,x,y,warehouse)
        if front == ']':
            move2((x,y-1), m, warehouse)
            return move_self(robot,x,y,warehouse)
    move2((x,y), m, warehouse)
    return move_self(robot,x,y,warehouse)
        

def part_two():
    GPS_sum = 0
    warehouse, moves = get_input()
    for x, line in enumerate(warehouse):
        warehouse[x] = list(itertools.chain.from_iterable([('@','.') if c=='@' else ('[',']') if c=='O' else (c,c) for c in line]))
    for x,line in enumerate(warehouse):
        for y,c in enumerate(line):
            if c == '@':
                robot = (x,y)
    for m in moves:
        if can_move2(robot, m, warehouse):
            robot, warehouse = move2(robot, m, warehouse)
    for x,row in enumerate(warehouse):
        for y,c in enumerate(row):
            if warehouse[x][y] == '[':
                GPS_sum += GPS(x,y)
    return GPS_sum

def debug_game2():
    warehouse, moves = get_input()
    for x, line in enumerate(warehouse):
        warehouse[x] = list(itertools.chain.from_iterable([('@','.') if c=='@' else ('[',']') if c=='O' else (c,c) for c in line]))
    for x,line in enumerate(warehouse):
        for y,c in enumerate(line):
            if c == '@':
                robot = (x,y)
    while True:
        pprint(warehouse)
        m = raw_input()
        if m in '<>v^':
            if can_move2(robot, m, warehouse):
                robot, warehouse = move2(robot, m, warehouse)

print part_two()
