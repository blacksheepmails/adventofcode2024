def get_input():
    topo = []
    with open('day_ten_input.txt', 'r') as f:
        for l in f.readlines():
            topo.append([int(c) for c in l.strip()])
    return topo

def print_topo(topo):
    for row in topo:
        print "".join([str(c) for c in row])

def get_trailheads(topo):
    trailheads = set()
    for x in xrange(len(topo)):
        for y in xrange(len(topo[0])):
            if topo[x][y] == 0:
                trailheads.add((x,y))
    return trailheads
 
def step(point, topo):
    def inbounds(a,b):
        return a >= 0 and b >= 0 and a < len(topo) and b < len(topo[0])
    next_points = set()
    x,y = point
    elevation = topo[x][y]
    directions = [(-1,0),(1,0),(0,1),(0,-1)]
    for (a,b) in [(dx+x, dy+y) for (dx,dy) in directions]:
        if inbounds(a,b) and topo[a][b] == elevation + 1:
            next_points.add((a,b))
    return next_points

def find9s(point,topo):
    (x,y) = point
    elevation = topo[x][y]
    if elevation == 9:
        return {point}
    else:
        next9s = [find9s(s,topo) for s in step(point,topo)]
        if len(next9s) == 0:
            return set()
        return set.union(*[find9s(s,topo) for s in step(point,topo)])
    
def part_one():
    score_sum = 0
    topo = get_input()
    for t in get_trailheads(topo):
        ends = find9s(t, topo)
        score_sum += len(ends)
    return score_sum

def num_trails_from(point, topo, num_trails_from_point):
    if point in num_trails_from_point:
        return num_trails_from_point[point]
    (x,y) = point
    elevation = topo[x][y]
    if elevation == 9:
        num_trails_from_point[point] = 1
        return 1
    return sum([num_trails_from(new_point, topo, num_trails_from_point) for new_point in step(point, topo)])

def part_two():
    rating_sum = 0
    num_trails_from_point = {}
    topo = get_input()
    for t in get_trailheads(topo):
        rating_sum += num_trails_from(t, topo, num_trails_from_point)
    return rating_sum

print part_two()
