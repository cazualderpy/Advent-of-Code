import heapq
import math
import sys
from collections import deque

datei = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

rooms = {}
with open(datei) as f:
    for block in f.read().strip().split("\n\n\n"):
        header, letters, walls = block.split("\n\n")
        name = header.split('"')[1]
        rooms[name] = (letters.splitlines(), walls.splitlines())

n = len(rooms["T"][1])
mid = n // 2

tueren = {
    "oben":   (0, mid),
    "unten":  (n - 1, mid),
    "rechts": (mid, n - 1),
    "links":  (mid, 0)
}

SCHRITT = {"oben": (-1, 0), "unten": (1, 0), "links": (0, -1), "rechts": (0, 1)}
GEGENUEBER = {"oben": "unten", "unten": "oben", "links": "rechts", "rechts": "links"}

EXPANSIONEN = 8


def bfs(walls: list[str], start: tuple[int, int]) -> dict[tuple[int, int], int]:
    rows, cols = len(walls), len(walls[0])
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in SCHRITT.values():
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if walls[nr][nc] == "#":
                continue
            if (nr, nc) in dist:
                continue
            dist[(nr, nc)] = dist[(r, c)] + 1
            queue.append((nr, nc))
    return dist


def block_tabelle(letters: list[str], unter: dict) -> dict[tuple[str, str], float]:
    tabelle = {}
    for tuer, (sr, sc) in tueren.items():
        start = (sr, sc, tuer)
        dist = {start: 0}
        heap = [(0, start)]
        while heap:
            d, (r, c, t) = heapq.heappop(heap)
            if d > dist[(r, c, t)]:
                continue
            raum = letters[r][c]
            nachbarn = []
            for t2 in tueren:
                kosten = unter[raum][(t, t2)]
                if t2 != t and kosten < math.inf:
                    nachbarn.append(((r, c, t2), kosten))
            dr, dc = SCHRITT[t]
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                nachbarn.append(((nr, nc, GEGENUEBER[t]), 1))
            for knoten, kosten in nachbarn:
                if d + kosten < dist.get(knoten, math.inf):
                    dist[knoten] = d + kosten
                    heapq.heappush(heap, (d + kosten, knoten))
        for ziel, (zr, zc) in tueren.items():
            tabelle[(tuer, ziel)] = dist.get((zr, zc, ziel), math.inf)
    return tabelle


door_dist = {}
for name, (letters, walls) in rooms.items():
    door_dist[name] = {}
    for tuer, start in tueren.items():
        dist = bfs(walls, start)
        for ziel, pos in tueren.items():
            door_dist[name][(tuer, ziel)] = dist.get(pos, math.inf)

for _ in range(EXPANSIONEN + 1):
    door_dist = {name: block_tabelle(letters, door_dist) for name, (letters, walls) in rooms.items()}

print(door_dist["T"][("links", "rechts")])
