from collections import deque

SIZE = 16
flood = [[0]*SIZE for _ in range(SIZE)]

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

def is_valid(x, y):
    return 0 <= x < SIZE and 0 <= y < SIZE

# Initialize Manhattan distance
def init_flood():
    for x in range(SIZE):
        for y in range(SIZE):
            d1 = abs(x-7) + abs(y-7)
            d2 = abs(x-7) + abs(y-8)
            d3 = abs(x-8) + abs(y-7)
            d4 = abs(x-8) + abs(y-8)
            flood[x][y] = min(d1, d2, d3, d4)

# Flood fill BFS
def flood_fill():
    q = deque()

    centers = [(7,7),(7,8),(8,7),(8,8)]
    for x,y in centers:
        flood[x][y] = 0
        q.append((x,y))

    while q:
        x,y = q.popleft()

        for d in range(4):
            nx = x + dx[d]
            ny = y + dy[d]

            if is_valid(nx, ny):
                if flood[nx][ny] > flood[x][y] + 1:
                    flood[nx][ny] = flood[x][y] + 1
                    q.append((nx, ny))

# Print grid
def print_flood():
    for y in range(SIZE-1, -1, -1):
        for x in range(SIZE):
            print(f"{flood[x][y]:2}", end=" ")
        print()

init_flood()
flood_fill()
print_flood()