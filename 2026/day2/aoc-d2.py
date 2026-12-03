# Advent of Code Day 2

track_raw = "roygbvroygbv"
#program_raw = "vvvvvv"

with open('input.txt','rt') as input_text:
    program_raw = input_text.read()

def main():
    moves = programmed_route(track_raw, program_raw)
    print("Program took " + str(moves) +" moves to complete")

def programmed_route(track,program):
    prev_step = track[0]
    prev_pos = 0
    total_moves = 0
    
    for step in program:
        #print("The previous program step was " + prev_step)
        #print("The current program step is " + step)
        if step == prev_step:
            total_moves += 6
        else:
            for i, letter in enumerate(track):        
                if step == letter and i > prev_pos:
                    #print(step, letter)
                    total_moves += i - prev_pos
                    prev_pos = i%6
                    break
        
        prev_step = step
    return total_moves
    
if __name__ == "__main__":
    main()