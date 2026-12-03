with open("2026/Foggy Forest/input", "r", encoding="utf-8") as file:
    input = [line.strip() for line in file if line.strip()]

m = len(input)
n = len(input[0])
res = 0

for dist in range(1, min(m, n)):
    for i in range(m - dist):
        for j in range(n - dist):
            for d in range(dist):
                if (input[i][j + d] == '#' and             
                    input[i + d][j + dist] == '#' and      
                    input[i + dist][j + dist - d] == '#' and 
                    input[i + dist - d][j] == '#'):  
                    res += 1

print(res)