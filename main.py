# Tiny Maze: BFS shortest path S->E per maze, -1 if unreachable.
# The grid is padded with a wall border so neighbour steps never
# wrap or leave the board; fewest bytes wins among correct entries.
import sys, os
from glob import glob

files = glob('/input/*.in')
text = open(files[0]).read() if files else sys.stdin.read()
tokens = iter(text.split())
answers = []
for _ in range(int(next(tokens))):
    rows, cols = int(next(tokens)), int(next(tokens))
    width = cols + 2
    grid = '#' * width
    for _ in range(rows):
        grid += '#' + next(tokens) + '#'
    grid += '#' * width
    start = grid.index('S')
    dist = {start: 0}
    queue = [start]
    found = -1
    for pos in queue:
        if grid[pos] == 'E':
            found = dist[pos]
            break
        for nxt in (pos + 1, pos - 1, pos + width, pos - width):
            if grid[nxt] != '#' and nxt not in dist:
                dist[nxt] = dist[pos] + 1
                queue.append(nxt)
    answers.append(str(found))
result = '\n'.join(answers)
if files:
    os.makedirs('/output', exist_ok=True)
    name = files[0].split('/')[-1][:-3] + '.out'
    open('/output/' + name, 'w').write(result)
else:
    print(result)
