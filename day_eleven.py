def blink(stones):
    new_stones = []
    for stone in stones:
        if stone == 0:
            new_stones.append(1)
        elif len(str(stone)) % 2 == 0:
            l = len(str(stone))
            new_stones.append(int(str(stone)[0:l/2]))
            new_stones.append(int(str(stone)[l/2:]))
        else:
            new_stones.append(stone*2024)
    return new_stones

def part_one(stones = [0, 7, 6618216, 26481, 885, 42, 202642, 8791], times = 25):
    for i in xrange(times):
        stones = blink(stones)
    return len(stones)

#index is (stone, times), remembers length of single stone after times blinks
memo = {}

#returns length of stones after times blinks
def blink_times(stones, times):
    if times == 0:
        return len(stones)
    length = 0
    for stone in stones:
        if (stone,times) in memo:
            length += memo[(stone,times)]
        else:
            if stone == 0:
                new_from_stone = blink_times([1], times-1)
                memo[(stone, times)] = new_from_stone
                length += new_from_stone
            elif len(str(stone)) % 2 == 0:
                l = len(str(stone))
                a = int(str(stone)[0:l/2])
                b = int(str(stone)[l/2:])
                memo[(stone, times)] = blink_times([a], times-1) + blink_times([b], times-1)
                length += memo[(stone,times)]
            else:
                memo[(stone, times)] = blink_times([stone*2024], times-1)
                length += memo[(stone,times)]
    return length

def part_two(stones = [0, 7, 6618216, 26481, 885, 42, 202642, 8791], times = 75):
    return blink_times(stones, times)
print part_one()
print 
print part_two()
