import re

def parse_block(block):
    pattern = r'X.(\d+), Y.(\d+)'
    for i, rule in enumerate(block):
        block[i] = list(map(int, re.search(pattern, rule).groups()))
    return block

def get_input():
    with open('day_thirteen_input.txt', 'r') as f:
        return [parse_block(block.strip().split('\n')) for block in f.read().split('\n\n')]

def part_one():
    inp = get_input()
    return sum(min_tokens_1(machine) for machine in inp)

def min_tokens_1(machine):
    button_a, button_b, prize = machine
    tokens = 1e6
    for a in range(100):
        x = prize[0] - button_a[0] * a
        y = prize[1] - button_a[1] * a

        bx = float(x) / button_b[0]
        by = float(y) / button_b[1]
        if bx == by == int(bx) == int(by):
            tokens = min(tokens, 3 * a + by)

    return int(tokens) if tokens < 1e6 else 0


def min_tokens_2(machine):
    [x1, y1], [x2, y2], [t1, t2] = machine
    t1 += 10000000000000
    t2 += 10000000000000
    b = (t1 * y1 - t2 * x1) / float(x2 * y1 - x1 * y2)
    a = (t1 - b * x2) / float(x1)
    return int(3 * a + b) if (int(a) == a and int(b) == b) else 0


def part_two():
    inp = get_input()
    return sum(min_tokens_2(machine) for machine in inp)


print(part_one())
print(part_two())
