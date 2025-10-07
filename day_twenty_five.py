def get_input():
    locks = []
    keys = []
    with open('day_twenty_five_input.txt', 'r') as f:
        # with open('test.txt', 'r') as f:
        while True:
            schematic = [0] * 5
            line = f.readline()
            if not line:
                break
            schematic_type = line[0]
            for i in xrange(5):
                line = f.readline().strip()
                for i, c in enumerate(line):
                    if c == '#':
                        schematic[i] += 1
            if schematic_type == '.':
                keys.append(schematic)
            else:
                locks.append(schematic)
            f.readline()
            f.readline()
    print locks
    print keys
    return locks, keys

def overlaps(key, lock):
    for tooth, pin in zip(key, lock):
        if tooth + pin > 5:
            return True
    return False


def part_one():
    locks, keys = get_input()
    compatible_pairs = 0
    for lock in locks:
        for key in keys:
            if not overlaps(key, lock):
                compatible_pairs += 1
    return compatible_pairs

print 'hihihihi' * 3 * 3
print part_one()
