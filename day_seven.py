def get_input():
    with open('day_seven_input.txt', 'r') as f:
        return [line.strip() for line in f.readlines()]


def part_one():
    equations = get_input()

    total_values = 0
    for line in equations:
        target, atoms = line.split(':')
        target = int(target)
        atoms = list(map(int, atoms.strip().split(' ')))
        if is_calibrateable_1(target, atoms):
            total_values += target

    return total_values

def is_calibrateable_1(target, atoms):
    if len(atoms) == 1:
        return target == atoms[0]

    atoms_sum = list(atoms)
    first = atoms_sum.pop(0)
    atoms_sum[0] += first


    atoms_mult = list(atoms)
    first = atoms_mult.pop(0)
    atoms_mult[0] *= first
    return (is_calibrateable_1(target, atoms_mult) or
            is_calibrateable_1(target, atoms_sum))

def part_two():
    equations = get_input()

    total_values = 0
    for line in equations:
        target, atoms = line.split(':')
        target = int(target)
        atoms = list(map(int, atoms.strip().split(' ')))
        if is_calibrateable_2(target, atoms):
            total_values += target

    return total_values

def is_calibrateable_2(target, atoms):
    if len(atoms) == 1:
        return target == atoms[0]

    atoms_sum = list(atoms)
    first = atoms_sum.pop(0)
    atoms_sum[0] += first

    atoms_mult = list(atoms)
    first = atoms_mult.pop(0)
    atoms_mult[0] *= first

    atoms_concat = list(atoms)
    first = atoms_concat.pop(0)
    atoms_concat[0] = int(str(first) + str(atoms_concat[0]))
    return (is_calibrateable_2(target, atoms_mult) or
            is_calibrateable_2(target, atoms_sum) or
            is_calibrateable_2(target, atoms_concat))

print part_one()
print part_two()
