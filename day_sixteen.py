from bisect import insort
import copy
import collections
import itertools

l = 1
def snow():
    import random
    import time
    def shift(line, direction=True):
        if direction == 'left':
            return line[l:] + [line[l]]
        elif direction == 'right':
            return [line[-l]] + line[:-l]
        else:
            return line
    def printsnow(flakes, flakes2, height=50):
        flakes = flakes[:height]
        flakes2 = flakes2[:height]
        flakes_sum = []
        for line,line2 in itertools.izip_longest(flakes,flakes2,fillvalue=[]):
            flakes_sum.append(['*' if '*' in (flake,flake2) else ' ' for flake,flake2 in itertools.izip_longest(line,line2,fillvalue=' ')])
        print '\n'*height
        print '\n'.join(''.join(line) for line in flakes_sum)
        print '\n' * (height - len(flakes_sum))
        print '                     ^                                 .'
        print '                    *o*                               \o/'
        print '___________________o*o*o_______________________________O______________'
    def add_flakes(length):
        flakes = [' '] * length
        num_flakes = random.randint(0, 2)
        for _ in range(num_flakes):
            flakes[random.randint(0, length - 1)] = '*'
        return flakes    
    flakes = []
    flakes2 = []
    wind = None
    counter = 0
    while True:
        if not wind and random.random() < .4:
            wind = 'left' if random.random() < .5 else 'right'
        if wind and random.random() < .3:
            wind = None
        printsnow(flakes,flakes2)
        flakes = [add_flakes(80)] + [shift(line, direction=wind) for line in flakes]
        if counter % 2 == 0:
            flakes2 = [add_flakes(80)] + flakes2
        counter += l
        time.sleep(0.5)
                                       
def get_input():
    maze = []
    filename = 'day_sixteen_input.txt'
 #   filename = 'test.txt'
    with open(filename, 'r') as f:
        for line in f.readlines():
            maze.append([c for c in line.strip()])
    start = None
    end = None
    for x,line in enumerate(maze):
        for y,cell in enumerate(line):
            if maze[x][y] == 'S':
                start = x,y
            elif maze[x][y] == 'E':
                end = x,y
    return maze, start, end

def pprint(maze):
    for row in maze:
        print  ''.join(row)

def printvisited(maze,visited):
    maze = copy.deepcopy(maze)
    for cell,_ in visited:
        x,y = cell
        if maze[x][y] == '#':
            raise Exception("can't visit walls bruuuuh")
        if isinstance(maze[x][y], str):
            maze[x][y] = 1
        else:
            maze[x][y] += 1
    for row in maze:
        print ''.join([str(x) for x in row])


def costs_neighbors(cost, cell, direction, maze):
    directions = [(-1,0),(1,0),(0,1),(0,-1)]
    neighbors = []
    for d in directions:
        x,y = cell[0]+d[0], cell[1]+d[1]
        if maze[x][y] in '.ES':
            dot_product = d[0]*direction[0] + d[1]*direction[1]
            if dot_product == 1:
                neighbors.append((cost+1, (x,y), d))
            if dot_product == 0:
                neighbors.append((cost+1001, (x,y), d))
    return neighbors

def part_one():
    maze, start, end = get_input()
    direction = (0,1)
    cue = [(0,start,direction)]
    visited = set()
    while cue:
        cost,cell,direction = cue.pop(0)
        visited.add((cell,direction))
        if cell == end:
            printvisited(maze, visited)
            return cost
        for cn in costs_neighbors(cost, cell, direction, maze):
            if (cn[1],cn[2]) not in visited:
                insort(cue, cn)
    
def backtrack(dest2origin, max_cost, start, cell, direction):
    cells = {cell}
    if cell == (7,15):
        print direction
    if cell != start:
        new_cells = []
        for cost,c,d in dest2origin[(cell,direction)]:
            if d == direction:
                cost -= 1001
            else:
                cost -= 1
            new_cells.append((cost,c,d))
        for cost,c,d in new_cells:
            if cost == min(new_cells)[0]:
                cells.update(backtrack(dest2origin, cost, start, c, d))
    return cells
        
def part_two():
    maze, start, end = get_input()
    direction = (0,1)
    cue = [(0,start,direction)]
    visited = set()
    dest2origin = collections.defaultdict(list)
    max_cost = None
    end_dir = None
    while cue:
        cost,cell,direction = cue.pop(0)
        if (cell,direction) not in visited:
            visited.add((cell,direction))
            if cell == end:
                end_dir = direction
                max_cost = cost
                break
            for cn in costs_neighbors(cost, cell, direction, maze):
                dest2origin[(cn[1],cn[2])].append((cost,cell,direction))
                insort(cue, cn)
    best_seats = backtrack(dest2origin, max_cost, start, end, end_dir)
    for x,y in best_seats:
        maze[x][y] = 'o'
    pprint(maze)
    return len(best_seats)



#snow()               
print part_two()
