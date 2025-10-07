import itertools


def get_input():
    with open('day_four_input.txt', 'r') as f:
        return [line.strip() for line in f.readlines()]


def part_1():
    puzzle = get_input()
    total = 0
    for i in xrange(len(puzzle)):
        for j in xrange(len(puzzle[0])):
            total += num_xmases_at(i, j, puzzle)
    return total


def num_xmases_at(i, j, puzzle):
    directions = set(itertools.product([-1, 0, 1], [-1, 0, 1])) - {(0, 0)}
    return sum(is_xmas(i, j, puzzle, direction) for direction in directions)


def is_xmas(i, j, puzzle, direction):
    for letter in 'XMAS':
        if i < 0 or j < 0 or i >= len(puzzle) or j >= len(puzzle[0]):
            return False
        if puzzle[i][j] != letter:
            return False
        i += direction[0]
        j += direction[1]

    return True


def part_2():
    puzzle = get_input()
    total = 0
    for i in xrange(len(puzzle)):
        for j in xrange(len(puzzle[0])):
            total += num_xmases_at2(i, j, puzzle)
    return total


def num_xmases_at2(i, j, puzzle):
    if puzzle[i][j] != 'A':
        return 0
    if i < 1 or j < 1 or i > len(puzzle) - 2 or j > len(puzzle[0]) - 2:
        return 0
    if set([puzzle[i - 1][j - 1], puzzle[i + 1][j + 1]]) != {'M', 'S'}:
        return 0
    if set([puzzle[i - 1][j + 1], puzzle[i + 1][j - 1]]) != {'M', 'S'}:
        return 0
    return 1


if __name__ == '__main__':
    print part_1()
    print part_2()
