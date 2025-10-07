import itertools
import pprint

def get_input():
#     return """AAAA
# BBCD
# BBCC
# EEEC""".split('\\n')
#     return """EEEEE
# EXXXX
# EEEEE
# EXXXX
# EEEEE""".split('\\n')
#     return """AAAAAA
# AAABBA
# AAABBA
# ABBAAA
# ABBAAA
# AAAAAA""".split('\\n')
    with open('day_twelve_input.txt', 'r') as f:
        return [line.strip() for line in f.readlines()]


def get_region(i, j, garden, seen):
    if (i, j) in seen:
        return 0, 0
    seen.add((i, j))

    area = 1
    perimeter = 0
    for di, dj  in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        idi, jdj = i + di, j + dj
        if touches_same_plot(idi, jdj, garden, garden[i][j]):
            darea, dperimeter = get_region(idi, jdj, garden, seen)
            area += darea
            perimeter += dperimeter
        else:
            perimeter += 1

    return area, perimeter


def touches_same_plot(i, j, garden, plot):
    if i < 0 or j < 0 or i >= len(garden) or j >= len(garden[0]):
        return False
    return garden[i][j] == plot


def part_1():
    garden = get_input()
    seen = set()

    price = 0
    for i, row in enumerate(garden):
        for j, plot in enumerate(row):
            if (i, j) in seen:
                continue
            area, perimeter = get_region(i, j, garden, seen)
            price += (area * perimeter)

    return price

UP, DOWN, LEFT, RIGHT = 'UDLR'

def get_region_2(i, j, garden, seen, region_to_cells, cell_to_region, region_gen, region=None):
    if (i, j) in seen:
        return 0, 0

    if region is None:
        region = next(region_gen)
    seen.add((i, j))
    plant = garden[i][j]
    region_to_cells[region].add((i, j))
    cell_to_region[(i, j)] = region

    area = 1
    perimeter = 0
    for di, dj  in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        idi, jdj = i + di, j + dj
        if touches_same_plot(idi, jdj, garden, garden[i][j]):
            darea, dperimeter = get_region_2(
                idi, jdj, garden, seen, region_to_cells, cell_to_region, region_gen, region=region)
            area += darea
            perimeter += dperimeter
        else:
            perimeter += 1

    return area, perimeter


import collections

DIRECTIONS = {
    DOWN: (1, 0),
    RIGHT: (0, 1),
    UP: (-1, 0),
    LEFT: (0, -1),
}

def part_2():
    garden = get_input()
    seen = set()
    region_to_cells = collections.defaultdict(set)
    cell_to_region = dict()
    region_gen = itertools.count()

    for i, row in enumerate(garden):
        for j, plot in enumerate(row):
            if (i, j) in seen:
                continue
            area, perimeter = get_region_2(
                i, j, garden, seen, region_to_cells, cell_to_region, region_gen)

    region_to_edges = collections.defaultdict(set)
    for region, region_cells in region_to_cells.items():
        for cell in region_cells:
            for direction, (di, dj)  in DIRECTIONS.items():
                i, j = cell
                if (i + di, j + dj) not in region_cells:
                    region_to_edges[region].add((i, j, direction))

    region_to_sides = {region: sorted([(edge,) for edge in edges])
                       for region, edges in region_to_edges.items()}

    # pprint.pprint(region_to_sides)
    for region, sides in region_to_sides.items():
        merge_sides(sides)

    # print()
    # pprint.pprint(region_to_sides)

    # print('\n'.join(garden))
    # pprint.pprint(region_to_cells)
    # pprint.pprint(region_to_edges)
    # pprint.pprint(region_to_sides)
    price = 0
    for region, cells in region_to_cells.items():
        price += len(cells) * len(region_to_sides[region])
        # print(region, len(cells), len(region_to_sides[region]))

    return price

PERPENDICULAR = {
    UP: (RIGHT, LEFT),
    DOWN: (RIGHT, LEFT),
    LEFT: (UP, DOWN),
    RIGHT: (UP, DOWN),
}

def merge_sides(sides, debug=False):
    if debug:
        print('\nmerging')
        print('sides', sides)
    for cur_side_i, side in enumerate(sides):
        if debug:
            print('side', side)
        for edge in side:
            # Could only deal with min/max for efficiency
            if debug:
                print('edge', edge)
            i, j, direction = edge
            for perp_direction in PERPENDICULAR[direction]:
                di, dj = DIRECTIONS[perp_direction]
                neighbor_edge = i + di, j + dj, direction
                if neighbor_edge in side:
                    # neighbor is already part of this same side
                    continue
                found_i = find_edge_in_region(neighbor_edge, sides)
                if debug:
                    print('f', found_i)
                if found_i is not None:
                    if debug:
                        print('found side', sides[found_i])
                    sides[cur_side_i] = side + sides[found_i]
                    del sides[found_i]
                    merge_sides(sides)
                # if region_to_edges[neighbor_side]

def find_edge_in_region(target_edge, sides):
    for i, side in enumerate(sides):
        if target_edge in side:
            return i
    return None

print(part_1())
print(part_2())
