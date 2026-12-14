import os
from collections import deque


def shortest(grid):
    rows, cols = len(grid), len(grid[0])
    start = end = None
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "S":
                start = (r, c)
            elif cell == "E":
                end = (r, c)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            return dist[r, c]
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                if (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    queue.append((nr, nc))
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        return
    if not names:
        return
    name = names[0]
    with open("/input/" + name) as f:
        tokens = f.read().split()
    answers = []
    i = 1
    for _ in range(int(tokens[0])):
        rows = int(tokens[i])
        i += 2  # skip R and C; each row token is one maze row
        answers.append(str(shortest(tokens[i:i + rows])))
        i += rows
    stem = name[:-3] if name.endswith(".in") else name
    out = "/output/" + stem + ".out"
    with open(out, "w") as f:
        f.write("\n".join(answers) + "\n")
    try:
        os.chmod(out, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
