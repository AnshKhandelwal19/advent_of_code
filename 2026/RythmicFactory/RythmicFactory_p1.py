with open("2026/RythmicFactory/input", "r", encoding="utf-8") as file:
    readFile = file.read().strip('\n')
    readFile = readFile.replace('[', '')
    readFile = readFile.replace(']', '')
    input = readFile.split(" ")

input = ['9', '*9', '/2', '1->9', 'oct', 'bksp']

def change(displayed, change):
    c_end = 0
    res = 0
    while displayed > 0:
        if displayed % 10 == int(change[0]):
            res += int(change[1]) * pow(10, c_end)
        else:
            res += displayed % 10 * pow(10, c_end)
        c_end += 1
        displayed = displayed // 10
    return res

def push_button(displayed, b):
    if isinstance(displayed, str):
        displayed = int(displayed, 8)
    if b.find('*') != -1:
        a = b.replace('*', '')
        displayed *= int(a)
    elif b.find('/') != -1:
        a = b.replace('/', '')
        displayed //= int(a)
    elif b == 'bksp':
        displayed = displayed // 10
    elif b == 'oct':
        displayed = oct(displayed)
    elif b.find('-') != -1:
        a = b.split("->")
        displayed = change(displayed, a)
    else:
        displayed *= 10
        displayed += int(b)
    return displayed

num_set = []
c = 0
for i in range(len(input)):
    displayed = push_button(0, input[i])
    num_set.append(displayed)
    for j in range(i + 1, len(input)):
        displayed = push_button(displayed, input[j])
        num_set.append(displayed)
        for k in range(j + 1, len(input)):
            num_set.append(push_button(displayed, input[k]))
            c += 1

print(num_set)
unique_ints = {int(x, 8) if isinstance(x, str) else x for x in num_set}
print(unique_ints, c)
unique_ints = set(unique_ints)
print(unique_ints)
total = sum(unique_ints)
print(total)