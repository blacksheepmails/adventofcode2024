import collections
import itertools

def get_input():
    city_map = []
    with open('day_eight_input.txt','r') as f:
        for line in f.readlines():
            city_map.append(line.strip())

    return city_map

def print_map(city_map):
    for line in city_map:
        print line

def display(antennas, antinodes, city_map):
    for i, row in enumerate(city_map):
        printrow = ''
        for j, point in enumerate(row):
            if (i,j) in antennas:
                printrow += city_map[i][j]
            elif (i,j) in antinodes:
                printrow += '#'
            else:
                printrow += '.'
        print printrow
    print '\n'

def inbounds(i,j, city_map):
    return i>=0 and j>=0 and i<len(city_map) and j<len(city_map[0])

def get_antinodes(antennas, city_map):
    nodes = set()
    for a,b in itertools.combinations(antennas, 2):
        nodes.add((2*a[0]-b[0], 2*a[1]-b[1]))
        nodes.add((2*b[0]-a[0], 2*b[1]-a[1]))
    return filter(lambda point: inbounds(point[0], point[1], city_map), nodes)

def get_antinodes2(antennas, city_map):
    nodes = set()
    for a,b in itertools.combinations(antennas, 2):
        point = a
        nodes.add(a)

        dif = (a[0]-b[0], a[1]-b[1])
        while True:
            point = (point[0]+dif[0],point[1]+dif[1])
            if not inbounds(point[0],point[1],city_map):
                break
            nodes.add(point)
        point = a
        while True:
            point = (point[0]-dif[0],point[1]-dif[1])
            if not inbounds(point[0],point[1],city_map):
                break
            nodes.add(point)
    return nodes

def day_one():
    city_map = get_input()
    freak_to_antennas = collections.defaultdict(set)
    antinodes = set()
    for i,row in enumerate(city_map):
        for j,point in enumerate(row):
            if point != '.':
                freak_to_antennas[point].add((i,j))

    for f in freak_to_antennas:
        antinodes.update(get_antinodes(freak_to_antennas[f], city_map))

    return len(antinodes)


def day_two():
    city_map = get_input()
    freak_to_antennas = collections.defaultdict(set)
    antinodes = set()
    for i,row in enumerate(city_map):
        for j,point in enumerate(row):
            if point != '.':
                freak_to_antennas[point].add((i,j))

    for f in freak_to_antennas:
        new_antinodes = get_antinodes2(freak_to_antennas[f], city_map)
        display(freak_to_antennas[f], new_antinodes, city_map)
        antinodes.update(get_antinodes2(freak_to_antennas[f], city_map))

    return len(antinodes)

print day_two()
