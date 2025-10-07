def get_coord(maze, letter):
    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == letter:
                return (x,y)

def get_input():
    maze = []
    with open('day_twenty_input.txt','r') as f:
        for line in f:
            maze.append(line.strip())
    return maze, get_coord(maze, 'S'), get_coord(maze, 'E')

def pprint(maze):
    for i, row in enumerate(maze):
        print row + '           ' + str(i)

def find_path(maze, start, end):
    neighbors = [(-1,0), (1,0), (0,-1), (0,1)]
    cur = start
    i = 0
    path_dict = {start: 0}
    path = [start]
    while cur != end:
        for dx,dy in neighbors:
            x,y = cur[0]+dx, cur[1]+dy
            if (x,y) != path[i-1] and maze[y][x] in [ '.', 'E']:
                cur = x,y
                i += 1
                path_dict[x,y] = i
                path.append((x,y))
    return path, path_dict

def skip_neighbors(d):
    cheats = {(0,0)}
    for step in xrange(d):
        neighbors = set()
        for dx,dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            for x,y in cheats:
                neighbors.add((x+dx, y+dy))
        cheats.update(neighbors)
    return cheats

def inbounds(maze, x, y):
    return x >= 0 and y >= 0 and x < len(maze) and y < len(maze[0])

def part_one():
    maze, start, end = get_input()
    path, path_dict = find_path(maze, start, end)
    cheats = skip_neighbors(2)
    num_good_cheats = 0
    for cell in path:
        for dx, dy in cheats:
            x,y = cell[0] + dx, cell[1] + dy
            if inbounds(maze, x, y) and maze[y][x] in ['.', 'E']:
                savings = path_dict[(x,y)] - path_dict[cell] - 2
                if savings >= 100:
                    num_good_cheats += 1
    return num_good_cheats

def part_one():
    maze, start, end = get_input()
    path, path_dict = find_path(maze, start, end)
    cheats = skip_neighbors(2)
    num_good_cheats = 0
    for cell in path:
        for dx, dy in cheats:
            x,y = cell[0] + dx, cell[1] + dy
            if inbounds(maze, x, y) and maze[y][x] in ['.', 'E']:
                savings = path_dict[(x,y)] - path_dict[cell] - 2
                if savings >= 100:
                    num_good_cheats += 1
    return num_good_cheats

def part_two():
    maze, start, end = get_input()
    path, path_dict = find_path(maze, start, end)
    cheats = skip_neighbors(20)
    num_good_cheats = 0
    for cell in path:
        for dx, dy in cheats:
            x,y = cell[0] + dx, cell[1] + dy
            if inbounds(maze, x, y) and maze[y][x] in ['.', 'E']:
                savings = path_dict[(x,y)] - path_dict[cell] - abs(dx) - abs(dy)
                if savings >= 100:
                    num_good_cheats += 1
    return num_good_cheats

print part_two()
