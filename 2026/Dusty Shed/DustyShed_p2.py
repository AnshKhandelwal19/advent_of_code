from collections import Counter

with open("2026/Dusty Shed/input", "r", encoding="utf-8") as file:
    input = [int(line.strip()) for line in file if line.strip()]

id_counts = Counter(input)

sorted_counts = id_counts.most_common()
print(sorted_counts[-1][0] * sorted_counts[-2][0] * sorted_counts[-3][0])
