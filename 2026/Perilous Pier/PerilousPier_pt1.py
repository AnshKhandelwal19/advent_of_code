from collections import Counter

with open("2026/Perilous Pier/input", "r", encoding="utf-8") as file:
    input = [line.strip() for line in file if line.strip()]

required_instructions = 0

for barcode in input:
    # Make a counter of the string, remove the '?' counter. The length of the counter is the minimum required
    key_count = Counter(barcode)
    key_count.pop('?', None)
    min_key_len = len(key_count)

    if min_key_len <= 1:
        required_instructions += 1
        continue

    # split the string with the current length, go through each one and any ? in our key can be filled with characters from other splits
    # if keys clash, this denom doesnt work, move up by 1
    # any '?' remaining can be filled with random values, so this is our min key length
    while min_key_len <= len(barcode):
        curr_key = list(barcode[0:min_key_len])
        curr_ptr = 0
        for ch in barcode:
            if curr_key[curr_ptr] == '?':
                curr_key[curr_ptr] = ch
            elif curr_key[curr_ptr] != ch and ch != '?':
                min_key_len += 1
                break
            curr_ptr += 1
            curr_ptr = curr_ptr % min_key_len
        if min_key_len == len(curr_key):
            required_instructions += min_key_len
            break

print(required_instructions)
