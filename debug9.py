import norvig9
import day_nine

i = 222

while True:
    i+=1
    if len(str(i)) %2 == 0:
        continue
    if not (norvig9.ans2_from_int(i) == day_nine.part_two(i)):
        print(i, norvig9.ans2_from_int(i), day_nine.part_two(i))
