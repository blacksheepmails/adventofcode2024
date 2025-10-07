import cProfile
import random

A = 59397658
B = 0
C = 0
program = [2,4,1,1,7,5,4,6,1,4,0,3,5,5,3,0]
# B = A mod 8
# if B odd: B -= l else: B += l
# C = A >> B
# B = B xor C
# B = B xor 4 # flip third least significant bit
# A = A >> 3
# output B % 8
# if A not 0, jump beginning

# A >= l6 mil a < l28 mil   
ptr = 0

def combo(operand):
    if operand >= 0 and operand <= 3:
        return operand
    elif operand == 4:
        return A
    elif operand == 5:
        return B
    elif operand == 6:
        return C
    else:
        raise Exception("invalid combo operand")

def print_state(opcode,operand):
    import sys
    print
    print opcode, operand
    print 'A', bin(A)
    print 'B', bin(B)
    print 'C', bin(C)
    print 'ptr', ptr
    sys.stdout.flush()

def do(opcode, operand):
    global A
    global B
    global C
    global ptr

    if opcode == 0:
        A = A/(2**combo(operand))
    elif opcode == 1:
        B = B^operand
    elif opcode == 2:
        B = combo(operand) % 8
    elif opcode == 3:
        if A != 0:
            ptr = operand
            return
    elif opcode == 4:
        B = B^C
    elif opcode == 5:
        ptr += 2
        return combo(operand) % 8
    elif opcode == 6:
        B = A/(2**combo(operand))
    elif opcode == 7:
        C = A/(2**combo(operand))
    else:
        raise Exception("invalid opcode")
    ptr += 2

def run():
    out = []
    while ptr < len(program):
        out.append(do(program[ptr], program[ptr+1]))
    return [x for x in out if x is not None]

def part_one():
    return ','.join([str(x) for x in run()])

def initialize(a):
    global A
    global B
    global C
    global ptr
    A = a
    B = 0
    C = 0
    ptr = 0

def part_two_slow():
    a = 0
    while run() != program:
        a += 1
        initialize(a)
    return a

def part_two():
    a_s = {0}
    for pos in xrange(len(program)-1,-1,-1):
        a_s = find_as(a_s, program[pos])
    return min(a_s)

def find_as(original_as, target):
    new_as = set()
    for a in xrange(8):
        for original_a in original_as:
            new_a = (original_a<<3) + a
            initialize(new_a)
            output = None
            while output is None:
                output = do(program[ptr], program[ptr+1])
            if output == target:
                new_as.add(new_a)
    return new_as

#print part_one()
#cProfile.run('part_two_slow()')
#cProfile.run('print part_two()')
A = 202366627359274
print run()
print part_two()
