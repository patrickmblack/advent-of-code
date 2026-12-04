# Advent of Code Day 2

track_raw = "roygbvroygbv"
#program_raw = "roygbvroygbvroygbv"

track_ref = "roygbv"
track_dict = {}

for index,letter in enumerate(track_ref):
    track_dict[letter] = index

with open('input.txt','rt') as input_text:
    program_raw = input_text.read().replace('\n','')

def main():
    moves = programmed_route(track_raw, program_raw)
    print('unoptimized moves: ' + str(moves))
    new_program = optimize_program(track_raw, program_raw)
    moves_optimal = programmed_route(track_raw, new_program)
    print('optimized moves: ' + str(moves_optimal))
    
def programmed_route(track, program):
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
    
def optimize_program(track, program_original):
    sort_order = 'roygbv'
    
    program_uniques = sorted(set(program_original), key=sort_order.index)
    test = program_uniques[0]
    program_uniques.remove(test)
    
    program_optimized = ''+test

    while len(program_uniques) > 0:
        score = 0
        hiscore = 0
        candidate = ''
        for testes in program_uniques:
            score = distance_between(test, testes)
            #print('testing ' + testes)
            if score >= hiscore:
                hiscore = score
                candidate = testes
                #print(candidate)
        program_optimized += candidate
        program_uniques.remove(candidate)
    return ''.join(sorted(program_original, key=program_optimized.index))

def distance_between(first, second):
    return abs(track_dict[first]-track_dict[second])


if __name__ == "__main__":
    main()