import collections
import re
import operator

def get_input():
    inputs = {}
    rules = []
    with open('day_twenty_four_input.txt', 'r') as f:
        for line in f:
            if line == '\n':
                break
            matches = re.match('([a-z]\d{2}): ([01])', line.strip())
            inputs[matches.group(1)] = bool(int((matches.group(2))))
        for line in f:
            matches = re.match('([a-z0-9]{3}) (XOR|OR|AND) ([a-z0-9]{3}) -> ([a-z0-9]{3})', line.strip())
            rules.append(matches.groups())
    return inputs, rules

def apply(rule, states):
    x, op, y, z = rule
    gates = {'OR':operator.__or__, 'AND':operator.__and__, 'XOR':operator.__xor__}
    states[z] = gates[op](states[x], states[y])

def get_big_endian(c, states):
    output = [wire for wire in states if wire.startswith(c)]
    output.sort(reverse=True)
    output = ['1' if states[wire] else '0' for wire in output]
    output = int(''.join(output), 2)
    return output

def day_one():
    states, rules = get_input()
    while rules:
        r = rules.pop(0)
        if r[0] in states and r[2] in states:
            apply(r, states)
        else:
            rules.append(r)
    return get_big_endian('z', states)

def compute_ancestors_and_descendents(rules):
    descendents = collections.defaultdict(set)
    ancestors = collections.defaultdict(set)
    for r in rules:
        add_descendents(r, descendents)
        add_ancestors(r, ancestors)
    return ancestors, descendents

def add_descendents(r, descendents):
    descendents[r[0]].add(r[3])
    descendents[r[2]].add(r[3])

def all_descendents(d, descendents):
    d_descendents = set(descendents[d])
    for descendent in descendents[d]:
        d_descendents = d_descendents.union(all_descendents(descendent, descendents))
    return d_descendents

def is_input(node):
    return node.startswith('x') or node.startswith('y')

def add_ancestors(rule, ancestors):
    if not is_input(rule[0]):
        ancestors[rule[3]].add(rule[0])
    if not is_input(rule[2]):
        ancestors[rule[3]].add(rule[2])

def all_ancestors(a, ancestors):
    a_ancestors = set(ancestors[a])
    for ancestor in ancestors[a]:
        a_ancestors = a_ancestors.union(all_ancestors(ancestor, ancestors))
    return a_ancestors

def is_ancestor(a, x, ancestors):
    return a in all_ancestors(x)

def shared_ancestors(nodes, ancestors):
    shared = all_ancestors(nodes[0], ancestors)
    for node in nodes[1:]:
        shared = shared.intersection(all_ancestors(node, ancestors))
    return shared

def not_descendents(ancestor, nodes, descendents):
    unknowns = set(nodes)
    for n in nodes:
        if n in descendents[ancestor]:
            unknowns.remove(n)
    if len(unknowns) == 0:
        return []
    for a in descendents[ancestor]:
        unknowns = not_descendents(a, unknowns, descendents)
    return unknowns

def swap(a, b, rules):
    new_rules = list(rules)
    for i in xrange(len(rules)):
        x,o,y,z = rules[i]
        if z == a:
            new_rules[i] = (x,o,y,b)
        if z == b:
            new_rules[i] = (x,o,y,a)
    return new_rules

def set_inputs(x, y):
    states = {}
    for i, xd in enumerate(x):
        p = len(x)-i-1
        states['x%02d' % p] = bool(int(xd))
    for i, yd in enumerate(y):
        p = len(y)-i-1
        states['y%02d' % p] = bool(int(yd))
    return states

#46 digit binary string with prepended 0s
def binary_string(number):
    return '0'*(48 - len(bin(number))) + bin(number)[2:]

def print_gates_and_states(gates, states):
    print map(lambda n: n + ':' + str(int(states[n])), gates)

# x and y are 45 digit boolean strings
def test(x, y, rules):
    states = set_inputs(x, y)
    x = get_big_endian('x', states)
    y = get_big_endian('y', states)
    z = x + y

    while rules:
        r = rules.pop(0)
        if r[0] in states and r[2] in states:
            apply(r, states)
        else:
            rules.append(r)
    wire_z = get_big_endian('z', states)
    target_z = set(['z%02d' % i for i in xrange(len(bin(z))-2)])
    diff_z = set(['z'+str(i) for (i,d) in enumerate(reversed(bin(z ^ wire_z)[2:])) if d=='1'])
    if 'z18' in diff_z:
        print ':('
        return
    print 'x         ', binary_string(x)
    print 'y         ', binary_string(y)
    print 'expected  ', binary_string(z)
    print 'reality   ', binary_string(wire_z)
    print 'difference', binary_string(wire_z^z)
    print 'len diff', len(diff_z)
    print 'diff', diff_z
    same_z = target_z - diff_z
    # print set(ancestors.keys()).intersection(*[all_ancestors('z%2d' %a, ancestors) for a in range(32,46)]),

    # print_gates_and_states(
    #     #shared_ancestors(['z18','z19'], ancestors).intersection(all_descendents('y18', descendents)),
    #     #all_ancestors('z40', ancestors).intersection(all_descendents('y39', descendents)),
        # set(ancestors.keys()).intersection(*[all_ancestors('z%2d' %a, ancestors) for a in range(32,46)]),
        # states)


def day_two():
    _, rules = get_input()
    rules = swap('z18','hmt', rules)
    rules = swap('z27','bfq', rules)
    rules = swap('z31','hkh', rules)


    ancestors, descendents = compute_ancestors_and_descendents(rules)
    zero = '0'*45
    ones = '1'*45
    alternating0 = '0'+'10'*22
    alternating1 = '1'+'01'*22
    new_rules = swap('fjp','bng', rules)

    # good_nodes =  ['rkt', 'nhg', 'hvb', 'sgt', 'tgd', 'qvw', 'jnn', 'mkj', 'ngj', 'mkh', 'bfs', 'pch', 'fmk', 'mwj', 'tst', 'rjr', 'wnj', 'qdw', 'wvn', 'swp', 'mcs', 'wbt', 'stg', 'kpt', 'cmh', 'pbr', 'cvp', 'jdb', 'stt', 'rbm', 'trp', 'trw', 'hqg', 'qpj', 'pmq', 'cff', 'spq', 'btb', 'rvq', 'fcs', 'vsd', 'prp', 'prr', 'bpn', 'hdg', 'dbr', 'fkm', 'dhg', 'kmk', 'smm', 'bdp', 'ckp', 'wts', 'pqj', 'nmb', 'vrj', 'vrh', 'csh', 'rdt', 'thv', 'qfq', 'ckj', 'jwh', 'hnt', 'hnv', 'nvc']
    # suspects = set(set().union(*ancestors.values()))# - set(good_nodes)
    # for suspect in suspects:
    #     for suspect2 in ['hmt','pfb','jss']:
    #         if suspect in all_ancestors(suspect2, descendents) or suspect2 in all_ancestors(suspect, descendents):
    #             print 'cycle'
    #         else:
    #             print '------------------------'
    #             print 'swapping ' + suspect2 + ' and ' + suspect
    #             new_rules = swap(suspect, suspect2, rules)
    #             test(ones, zero, list(new_rules))
    #             #test(ones, ones, list(new_rules))
    #             test_vector = ['0']*45
    #             test_vector[44-18] = '1'
    #             test_vector = ''.join(test_vector)
    #             test(zero, test_vector, list(new_rules))

    # test (alternating0, alternating0, list(rules))
    # test (alternating0, zero, list(rules))
    # test (alternating1, alternating1, list(rules))
    # test (alternating1, zero, list(rules))
    # test (alternating0, alternating1, list(rules))
    test(ones, zero, list(new_rules))
    test_vector = ['0']*45
    test_vector[44-39] = '1'
    test_vector = ''.join(test_vector)
    test(zero, test_vector, list(new_rules))
   # print '--------------------------------'
    # for i in xrange(45):
    #     test_vector = ['0']*45
    #     test_vector[i] = '1'
    #     test_vector = ''.join(test_vector)
    #     test(zero, test_vector, list(rules))
    #     print '--------------'
    # test_vector = ['0']*45
    # test_vector[44-39] = '1'
    # test_vector = ''.join(test_vector)
    # test(zero, test_vector, list(rules))

    #print 'shared ancestors', shared_ancestors(['z20','z21','z22','z23','z24','z25','z26'], ancestors)

#print day_one()
print day_two()




# x          0000001000000000000000000000000000000000000000
# y          0000000000000000000000000000000000000000000000
# expected   0000001000000000000000000000000000000000000000
# reality    0000010000000000000000000000000000000000000000
# difference 0000011000000000000000000000000000000000000000
# len diff 2
# diff set(['z39', 'z40'])
# suspects
# ['tkf:0', 'fjp:1', 'bng:0', 'vbm:1']


# x          0000000000000010000000000000000000000000000000
# y          0000000000000000000000000000000000000000000000
# expected   0000000000000010000000000000000000000000000000
# reality    0000000000000100000000000000000000000000000000
# difference 0000000000000110000000000000000000000000000000
# len diff 2
# diff set(['z31', 'z32'])
# suspects
# ['qhp:1', 'rjt:0', 'hkh:1', 'fqh:1']
# qhp, hkh

# symetric for inputs
# x          0000000000000000001000000000000000000000000000
# y          0000000000000000000000000000000000000000000000
# expected   0000000000000000001000000000000000000000000000
# reality    0000000000000000010000000000000000000000000000
# difference 0000000000000000011000000000000000000000000000
# len diff 2
# diff set(['z27', 'z28'])
# suspects
# ['bfq:1', 'ntr:1']

# symetric for x and y
# x          0000000000000000000000000000000000000000000000
# y          0000000000000000000000000001000000000000000000
# expected   0000000000000000000000000001000000000000000000
# reality    0000000000000000000000000010000000000000000000
# difference 0000000000000000000000000011000000000000000000
# len diff 2
# diff set(['z18', 'z19'])
# suspects
# ['hmt:1', 'pfb:1', 'jcr:0', 'jss:1']

# ['rkt', 'nhg', 'hvb', 'sgt', 'tgd', 'qvw', 'jnn', 'mkj', 'ngj', 'mkh', 'bfs', 'pch', 'fmk', 'mwj', 'tst', 'rjr', 'wnj', 'qdw', 'wvn', 'swp', 'mcs', 'wbt', 'stg', 'kpt', 'cmh', 'pbr', 'cvp', 'jdb', 'stt', 'rbm', 'trp', 'trw', 'hqg', 'qpj', 'pmq', 'cff', 'spq', 'btb', 'rvq', 'fcs', 'vsd', 'prp', 'prr', 'bpn', 'hdg', 'dbr', 'fkm', 'dhg', 'kmk', 'smm', 'bdp', 'ckp', 'wts', 'pqj', 'nmb', 'vrj', 'vrh', 'csh', 'rdt', 'thv', 'qfq', 'ckj', 'jwh', 'hnt', 'hnv', 'nvc']


# hypothesis: z27 and z28 are swapped, z31 and z32 are swapped,
