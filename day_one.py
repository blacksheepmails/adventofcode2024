import collections

def get_input():
    lista = []
    listb = []
    with open("day_one_input.txt", 'r') as f:
        for line in f:
            (a,b) = line.strip().split('   ')
            lista.append(int(a))
            listb.append(int(b))
    return (lista, listb)

def part_one():
    (lista, listb) = get_input()
    
    return sum([abs(aa-bb) for aa, bb in zip(sorted(lista),sorted(listb))])
    

def part_two():
    score = 0
    (lista, listb) = get_input()
    counta = collections.Counter(lista)
    countb = collections.Counter(listb)
    for (a, af) in counta.items():
        if a in countb:
            score += a*af*countb[a]

    return score

print part_two()
