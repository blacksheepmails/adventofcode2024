def get_reports():    
    reports = []
    with open("day_two_input.txt", 'r') as f:
        for line in f:
            reports.append([int(level) for level in line.strip().split()])

    return reports

def all_increasing(report):
    for (left,right) in zip(report,report[1:]):
        if left >= right:
            return False
    return True

def all_decreasing(report):
    for (left,right) in zip(report,report[1:]):
        if left <= right:
            return False
    return True

def gradual(report):
    for (left,right) in zip(report,report[1:]):
        dif = abs(left-right)
        if dif > 3:
            return False
    return True

def is_report_safe(report):
    return (all_increasing(report) or all_decreasing(report)) and gradual(report)


def part_one():
    #return sum(map(is_report_safe, get_reports()))
    return sum([is_report_safe(r) for r in get_reports()])


def perm_remove_one(array):
    for i in xrange(len(array)):
        yield array[:i] + array[i+1:]


def part_two():
    return sum(any([is_report_safe(perm) for perm in perm_remove_one(report)]) for report in get_reports())



print part_one()

print part_two()
