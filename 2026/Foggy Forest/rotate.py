l = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

m, n = len(l), len(l[0])
d = 0
while d < m - 1:
    print(l[0][0 + d], l[0 + d][2])
    print(l[2 - d][0], l[2][2 - d])
    print('---')
    d += 1
        