def get_input():
    connections = {}
    with open('day_twenty_three_input.txt', 'r') as f:
        for line in f:
            a = line[:2]
            b = line[3:5]
            if a not in connections:
                connections[a] = set()
            if b not in connections:
                connections[b] = set()
            connections[a].add(b)
            connections[b].add(a)
    return connections

def is_node_connected_to(a, nodes, connections):
    for node in nodes:
        if a not in connections[node]:
            return False
    return True

def day_one():
    connections = get_input()
    triples = set()
    for computer in connections:
        if computer.startswith('t'):
            for computer2 in connections[computer]:
                for computer3 in connections[computer2]:
                    if computer3 in connections[computer]:
                        triples.add(tuple(sorted([computer, computer2, computer3])))
    return len(triples)

def day_two():
    connections = get_input()
    connected_components = set()
    for a in connections:
        for b in connections[a]:
            for c in connections[b]:
                if c in connections[a]:
                    connected_components.add(tuple(sorted([a, b, c])))
    while len(connected_components) > 1:
        bigger_connected_components = set()
        for cc in connected_components:
            for a in connections[cc[0]]:
                if is_node_connected_to(a, cc[1:], connections):
                    bigger_connected_components.add(tuple(sorted((a,) + cc)))
        connected_components = bigger_connected_components
    return ','.join(sorted(list(connected_components)[0]))

print day_one()
print day_two()
