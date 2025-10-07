import re
import functools

def get_input():
    patterns = []
    towels = []
    with open('day_nineteen_input.txt','r') as f:
        patterns.extend(f.readline().strip().split(', '))
        for line in f.readlines():
            if line.strip():
                towels.append(line.strip())
    return patterns, towels

def part_one():
    patterns, towels = get_input()
    regex = '^(' + '|'.join(patterns) + ')*$'
    matches = 0
    for towel in towels:
        if re.match(regex, towel):
            matches += 1
    return matches


cache = {'': 1}
def matches(patterns, towel, depth=0):
    print '  ' * depth, towel
    if towel in cache:
        return cache[towel]

    num_matches = 0
    for i in xrange(1, len(towel) + 1):
        if towel[:i] in patterns:
            num_matches += matches(patterns, towel[i:], depth=depth+1)
    cache[towel] = num_matches
    return num_matches

def part_two():
    patterns, towels = get_input()
    patterns = set(patterns)
    return sum(matches(patterns, towel) for towel in towels)

print part_one()
print part_two()
