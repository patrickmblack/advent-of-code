# Advent of Code Day 2

track_raw = "roygbvroygbv"
program = "roygbv"
#program = "r" + program_raw

prev_step = track_raw[0]
prev_pos = 0



total_moves = 0

for step in program:
    print("The previous program step was " + prev_step)
    print("The current program step is " + step)
    if step == prev_step:
        total_moves += 6
    else:
        for i, letter in enumerate(track_raw):        
            if step == letter and i > prev_pos:
                print(step, letter)
                total_moves += i - prev_pos
                prev_pos = i
                break
    
    prev_step = step
print(total_moves)
    