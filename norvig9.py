def get_input():
    return '22053'
    with open('day_nine_input.txt', 'r') as f:
        disk_image = f.read().strip()
        return [int(d) for d in disk_image]
    
empty = '.'

def first(iterable, default=None): 
    """The first element in an iterable, or the default if iterable is empty."""
    return next(iter(iterable), default)

def disk_layout(disk_map) -> list:
    """Convert a disk map into a disk layout."""
    layout = []
    for id, i in enumerate(range(0, len(disk_map), 2)):
        layout.extend(disk_map[i] * [id])
        if i + 1 < len(disk_map):
            layout.extend(disk_map[i + 1] * [empty])
    return layout

def compress_layout(layout: list) -> list:
    """Mutate layout by moving blocks one at a time from the end to the leftmost free space."""
    N    = len(layout)
    free = -1  # Start looking for free space from the left
    end  = N   # Start looking for non-empty blocks from the right
    while True:
        free = first(i for i in range(free + 1, N)    if layout[i] is empty)
        end  = first(i for i in range(end - 1, 0, -1) if layout[i] is not empty)
        if free is None or free >= end:
            return layout
        layout[free], layout[end] = layout[end], empty

def checksum(layout: list):
    """The sum of the product of the block position times the file ID number for all non-empty blocks."""
    return sum(i * id for i, id in enumerate(layout) if id is not empty)

def compress_layout2(disk_map):
    """Mutate layout by moving files one at a time from the end to the leftmost free space."""
    layout = disk_layout(disk_map)
    for file in file_slices(disk_map):
        free = find_freespace(layout, file)
        if free:
            layout[file], layout[free] = layout[free], layout[file]
    return layout

def file_slices(disk_map):
    """Given a disk map, find all the slice positions of files in the disk layout (last one first)."""
    slices = []
    block = 0
    for i, length in enumerate(disk_map):
        if i % 2 == 0:
            slices.append(slice(block, block + length))
        block += length
    slices.reverse()
    return slices

def find_freespace(layout, file_slice):
    """Find a slice position big enough to fit the given file slice, or return None if there is no position."""
    length = file_slice.stop - file_slice.start
    run = 0
    if empty not in layout:
        return None
    for i in range(layout.index(empty), len(layout)):
        if i >= file_slice.start:
            return None # We only want to move a file left, not right
        elif layout[i] is empty:
            run += 1
            if run == length:
                return slice(i + 1 - length, i + 1)
        else:
            run = 0
    return None

def ans2_from_int(x):
    cdisk = compress_layout2([int(c) for c in str(x)])
 #   print(cdisk)
    return checksum(cdisk)
print(ans2_from_int(12210))

#disk_map = get_input()
#print(checksum(compress_layout(disk_layout(disk_map))))
#print(checksum(compress_layout2(disk_map)))
 
