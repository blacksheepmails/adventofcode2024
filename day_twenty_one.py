codes = ['780A','846A','965A','386A','638A']
numeric = [['7','8','9'],
           ['4','5','6'],
           ['1','2','3'],
           ['','0','A']]
directional = [['','^','A'],
               ['<','v','>']]

def make_keypad(pad):
    keypad = {}
    for i, row in enumerate(pad):
        for j, cell in enumerate(row):
            keypad[cell] = i,j
    return keypad

numeric_keypad = make_keypad(numeric)
directional_keypad = make_keypad(directional)

def is_safe(path, start, danger):
    control_map = {'<':(0,-1), '>':(0,1), '^':(-1,0), 'v':(1,0)}
    cur = start
    for control in path[:-1]:
        dy, dx = control_map[control]
        cur = cur[0]+dy, cur[1]+dx
        if cur == danger:
            return False
    return True

def find_paths(keypad, start, end):
    controls = ''
    sy, sx = keypad[start]
    ey, ex = keypad[end]
    dy, dx = ey-sy, ex-sx
    if dx < 0:
        controls += '<'*abs(dx)
    else:
        controls += '>'*dx
    if dy < 0:
        controls += '^'*abs(dy)
    else:
        controls += 'v'*dy
    if len(controls) == 0 or controls[0] == controls[-1]:
        return [controls+'A']
    paths = [controls+'A', ''.join(reversed(controls))+'A']
    return [path for path in paths if is_safe(path, (sy,sx), keypad[''])]

cache = {}
def get_min_len(keypad, seq, level):
    if (seq, level) in cache:
        return cache[(seq, level)]
    min_len = 0
    cur = 'A'
    if level == 1:
        for c in seq:
            min_len += len(min(find_paths(keypad, cur, c), key=len))
            cur = c
    else:
        for c in seq:
            path_lens = []
            for path in find_paths(keypad, cur, c):
                path_lens.append(get_min_len(keypad, path, level-1))
            min_len += min(path_lens)
            cur = c
    cache[(seq, level)] = min_len
    return min_len

def complexity(code, seq_length):
    return int(code[:-1]) * seq_length

def min_len_wrapper(code, num_directional_keypads):
    cur = 'A'
    min_len = 0
    for c in code:
        path_lens = []
        for path in find_paths(numeric_keypad, cur, c):
            path_lens.append(get_min_len(directional_keypad, path, num_directional_keypads))
        min_len += min(path_lens)
        cur = c
    return min_len

def part_one():
    sum_complexity = 0
    for code in codes:
        min_len = min_len_wrapper(code, 25)
        sum_complexity += complexity(code, min_len)
    return sum_complexity

print part_one()
