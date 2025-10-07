from __future__ import print_function

DEBUG = not True

def get_input():
    if DEBUG:
        return '12210'
    with open('day_nine_input.txt', 'r') as f:
        disk_image = f.read().strip()
        return disk_image

def get_disk(disk_image):
    disk = []
    for i, digit in enumerate(disk_image):
        digit = int(digit)
        if i % 2 == 0:
            disk.extend([i/2]*digit)
        else:
            disk.extend([-1]*digit)
    return disk

def defrag(disk, freeptr, fileptr):
    disk[freeptr] = disk[fileptr]
    disk[fileptr] = -1
    while freeptr <= fileptr:
        if disk[freeptr] != -1:
            freeptr += 1
        else:
            break
    while freeptr <= fileptr:
        if disk[fileptr] == -1:
            fileptr -= 1
        else:
            break
    return (disk, freeptr, fileptr)

def checksum(disk):
    checksum = 0
    for i, digit in enumerate(disk):
        if digit != -1:
            checksum += i*digit
    return checksum

def part_one():
    disk_image = get_input()
    disk = get_disk(disk_image)
    freeptr = disk.index(-1)
    fileptr = len(disk)-1
    while freeptr < fileptr:
        (disk, freeptr, fileptr) = defrag(disk, freeptr, fileptr)
    return checksum(disk)

def defrag2(cdisk, fileptr):
    if DEBUG:
        print('d', cdisk, fileptr)
    while fileptr > 0 and cdisk[fileptr][1] == -1:
        fileptr -= 1

    filecount, filedata = cdisk[fileptr]
    if filecount == 0:
        return (cdisk, fileptr - 1)
    for freeptr, (freecount,data) in enumerate(cdisk):
        if freeptr >= fileptr:
            break
        if data == -1 and freecount >= filecount:
            cdisk[freeptr] = (filecount, filedata)
            cdisk[fileptr] = (filecount,-1)
            if freecount > filecount:
                cdisk.insert(freeptr+1, (freecount-filecount, -1))
            if DEBUG:
                print(str((cdisk,fileptr)))
            return (cdisk, fileptr)
    return (cdisk, fileptr-1)

def cdisk_to_disk(cdisk):
    disk = []
    for (count, data) in cdisk:
        disk.extend([data]*count)
    return disk

def part_two(disk_image=None):
    if disk_image is not None:
        disk_image = str(disk_image)
    else:
        disk_image = get_input()
    cdisk = zip([int(d) for d in disk_image], [i/2 if i%2 == 0 else -1 for i in range(len(disk_image))])
    cdisk = [(length, id_) for (length, id_) in cdisk if length]
    i = 0
    if DEBUG:
        print("here2", cdisk)
    while True:
        if i >= (len(cdisk) - 2):
            break
        left_length, left_id = cdisk[i]
        right_length, right_id = cdisk[i + 1]
        if left_id == right_id == -1:
            cdisk[i] = (left_length + right_length, -1)
            del cdisk[i+1]
        else:
            i += 1
    if DEBUG:
         print("here3", cdisk)
    fileptr = len(cdisk) - 1
    while fileptr > 0:
        (cdisk, fileptr) = defrag2(cdisk, fileptr)
    disk = cdisk_to_disk(cdisk)
    if DEBUG:
        print(disk)
    return checksum(disk)

#print part_one()
print(part_two())
 
