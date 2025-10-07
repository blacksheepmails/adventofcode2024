import copy

def read_input():
    lab_map = []
    with open('day_six_input.txt','r') as f:
        for line in f.readlines():
            lab_map.append([c for c in line.strip()])
    return lab_map


controls = {'>': (0,1), '<': (0,-1), '^': (-1,0), 'v': (1,0)}

turn = {'>':'v', 'v':'<', '<':'^', '^':'>'}

def get_dimensions(lab_map):
    return len(lab_map[0]), len(lab_map)

def inbounds(i,j,lab_map):
    width, height = get_dimensions(lab_map)
    return i >= 0 and j >= 0 and i < width and j < height

def step(i,j,lab_map):
    movei, movej = controls[lab_map[i][j]]
    if inbounds(i+movei, j+movej, lab_map):
        if lab_map[i+movei][j+movej] == '.':
            lab_map[i+movei][j+movej] = lab_map[i][j]
            lab_map[i][j] = '.'
            return (i+movei, j+movej, lab_map)
        else:
            lab_map[i][j] = turn[lab_map[i][j]]
            return (i, j, lab_map)
    raise IndexError

def get_space_in_front(i, j, lab_map):
    movei, movej = controls[lab_map[i][j]]
    return i + movei, j + movej

def get_guard_index(lab_map):
    width, height = get_dimensions(lab_map)
    for i in xrange(width):
        for j in xrange(height):
            if lab_map[i][j] in controls:
                return (i,j)
    return None

def print_map(lab_map):
    for row in lab_map:
        print ''.join([str(i) for i in row])
    print

def part_one():
    lab_map = read_input()
    visited_map = [[0]*len(lab_map[0]) for _ in lab_map]
    i,j = get_guard_index(lab_map)
    while True:
        visited_map[i][j] = 1
        try:
            (i,j,lab_map) = step(i,j,lab_map)
        except IndexError:
            break
    return sum([sum(row) for row in visited_map])

def has_cycle_with_obstacle_in_front(lab_map):
    lab_map = copy.deepcopy(lab_map)
    i, j = get_guard_index(lab_map)
    fronti, frontj = get_space_in_front(i, j, lab_map)
    if lab_map[fronti][frontj]=='#':
        return False

    lab_map[fronti][frontj]='#'
    
    (width, height) = get_dimensions(lab_map)
    visited_map = [[set() for _ in xrange(width)] for _ in xrange(height)]
    i,j = get_guard_index(lab_map)
    while True:
        try:
            (i,j,lab_map) = step(i,j,lab_map)
            if lab_map[i][j] in visited_map[i][j]:
                return True
            visited_map[i][j].add(lab_map[i][j])
        except IndexError:
            break
        
    return False

def part_two():
    lab_map = read_input()
    total_cyclic_obstacles = 0
    total_obstacles_tried = 0 
    i,j = get_guard_index(lab_map)
    visited_indices = {(i,j)}
    while True:
        try:
            (i,j,lab_map) = step(i,j,lab_map)
            front_space = get_space_in_front(i, j, lab_map)
            if front_space not in visited_indices:
                visited_indices.add(front_space)
                total_obstacles_tried += 1
                if has_cycle_with_obstacle_in_front(lab_map):
                    total_cyclic_obstacles += 1 
        except IndexError:
            break
    return total_cyclic_obstacles

print part_one()
print part_two()
