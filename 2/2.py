import time

def calc_distance(lengths: dict, program: str) -> int:
    position = "r"
    distance = 0
    for letter in program:
        distance += lengths[position][letter]
        position = letter
    return distance

start = time.time_ns() / 1_000_000
PATTERN = "roygbv"
sort_alphabet = {letter: idx for idx, letter in enumerate(PATTERN[0] + PATTERN[-1:0:-1])}
lengths = {
    letter: {
        letter2: (idx2 - idx - 1) % len(PATTERN) + 1  for idx2, letter2 in enumerate(PATTERN)
    } for idx, letter in enumerate(PATTERN)
}
with open("2/input.txt") as f:
    program = f.readline()[:-1] # assume end of line
rearranged_program = sorted(program, key=lambda letter: sort_alphabet[letter])
distance = calc_distance(lengths, program)
rearranged_distance = calc_distance(lengths, rearranged_program)
end = time.time_ns() / 1_000_000
print(f"Distance: {distance}")
print(f"Rearranged distance: {rearranged_distance}")
print(f"Took {end-start} ms")