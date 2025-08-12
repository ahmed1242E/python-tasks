from itertools import product

# Read input
K, M = map(int, input().split())
lists = []

for _ in range(K):
    data = list(map(int, input().split()))
    Ni, elements = data[0], data[1:]
    lists.append(elements)

# Generate all possible combinations
max_val = 0
for combo in product(*lists):
    total = sum(x**2 for x in combo) % M
    max_val = max(max_val, total)

print(max_val)