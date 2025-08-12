import re

# Read input
N, M = map(int, input().split())
matrix = [input() for _ in range(N)]

# Read column-wise
decoded = "".join(matrix[row][col] for col in range(M) for row in range(N))

# Replace unwanted sequences between alphanumerics with space
decoded_clean = re.sub(r'(?<=\w)[^a-zA-Z0-9]+(?=\w)', ' ', decoded)

print(decoded_clean)