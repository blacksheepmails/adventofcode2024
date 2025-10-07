import heapq

SIZE = 71

def get_input():
    with open('day_eighteen_input.txt','r') as f:
        coords = []
        for line in f.readlines():
            x,y = line.strip().split(',')
            coords.append((int(x),int(y)))
    return coords

def inbounds(x, y):
    return x >= 0 and y >= 0 and x < SIZE and y < SIZE

def Astar(maze, frontier_heap, frontier_set, visited, end):
    directions = [(-1,0),(1,0),(0,1),(0,-1)]
    while frontier_heap:
        _, node, path = heapq.heappop(frontier_heap)
        # pprint_path(maze, path)
        # raw_input()
        for dx,dy in directions:
            x,y = node[0]+dx, node[1]+dy
            if inbounds(x,y) and maze[y][x] == 0 and (x,y) not in visited:
                new_path = path + [(x,y)]
                if (x,y) == end:
                    return new_path
                if (x,y) not in frontier_set:
                    frontier_set.add((x,y))
                    cost = len(new_path) + abs(end[0]-x) + abs(end[1]-y)
                    heapq.heappush(frontier_heap, (cost, (x,y), new_path))
        visited.add(node)


def pprint(maze):
    for row in maze:
        print ''.join([str(x) for x in row])

def pprint_path(maze, path):
    import copy
    print '\n'*40
    new_maze = copy.deepcopy(maze)
    for x, y in path:
        new_maze[y][x] = '.'
    pprint(new_maze)


def part_one():
    coords = get_input()
    maze = [[0]*SIZE for _ in xrange(SIZE)]
    for x,y in coords[:1024]:
        maze[y][x] = 1
    pprint(maze)
    frontier_heap = [(SIZE*2, (0,0), [(0,0)])]
    heapq.heapify(frontier_heap)
    return len(Astar(maze, frontier_heap, set((0,0)), set(), (SIZE-1,SIZE-1))) - 1

def part_two():
    coords = get_input()
    maze = [[0]*SIZE for _ in xrange(SIZE)]
    for step, (x,y) in enumerate(coords):
        print step, x, y
        maze[y][x] = 1
        frontier_heap = [(SIZE*2, (0,0), [(0,0)])]
        heapq.heapify(frontier_heap)
        path = Astar(maze, frontier_heap, set((0,0)), set(), (SIZE-1,SIZE-1))
        if path == None:
            return step

print part_one()
print part_two()
