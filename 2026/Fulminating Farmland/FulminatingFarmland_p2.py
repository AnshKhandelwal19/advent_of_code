from collections import Counter

with open("2026/Fulminating Farmland/input", "r", encoding="utf-8") as file:
    input = file.read().strip('\n')
# move char : index
moves = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

instruction_order = 'rvbgyo'
move_count = Counter(input)
ordered_move = "".join([
    "".join([ch] * move_count[ch])
    for ch in instruction_order
    if ch in move_count
])

res = last_pos = 0
for ch in ordered_move:
    next_pos = moves[ch]
    if next_pos > last_pos:
        res += (next_pos - last_pos)
    else:
        res += (6 - last_pos + next_pos)
    last_pos = next_pos

print(res)

