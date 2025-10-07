from collections import defaultdict

def get_input():
    rules = defaultdict(set)
    updates = []
    with open('day_five_input.txt','r') as f:
        while True:
            line = f.readline().strip()
            if not line:
                break
            first, second = line.split('|')
            rules[first].add(second)
        while True:
            line = f.readline().strip()
            if not line:
                break
            updates.append(line.split(','))
    return (rules, updates)

def is_rule_following(rules, update):
    for i in xrange(len(update)):
        for j in xrange(i):
            if update[j] in rules[update[i]]:
                return False
    return True

def midpoint(update):
    return int(update[(len(update)-1) / 2])

def part_one():
    rules, updates = get_input()
    sum_midpoints = 0
    for update in updates:
        if is_rule_following(rules, update):
            sum_midpoints += midpoint(update)
    return sum_midpoints


## slow but works. puts an out of place item directly after the key element. is it the list concat that's slowing things down??
def reorder2(rules, update):
    i = 0
    while True:
        if i == len(update):
            break
        j = 0
        while True:
            if j == i:
                break
            if update[j] in rules[update[i]]:
                # how do I make this part faster?
                update = update[:j] + update[j+1:i+1] + [update[j]] + update[i+1:]
                i-=1
            else:
                j+=1
        i+=1
    return update

## faster. recursively switches outoforder pairs, like pair sort.
def reorder(rules, update):
    for i in xrange(len(update)):
        right = update[i]
        for j in xrange(i):
            left = update[j]
            if left in rules[right]:
                update[i]=left
                update[j]=right
                break
    if not is_rule_following(rules,update):
        return reorder(rules,update)
    return update



def part_two():
    rules, updates = get_input()
    sum_midpoints = 0
    for update in updates:
        if not is_rule_following(rules, update):
            reordered = reorder(rules, update)
            sum_midpoints += midpoint(reordered)
    return sum_midpoints

print part_two()
