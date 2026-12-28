from typing import Final
import sys

CONNECTIONS: Final[int] = 10
boxes: list[tuple[int, int, int]] = []
with open("./test.txt", "r", encoding="utf8") as file:
    for line in file:
        x, y, z = map(int, line.strip().split(","))
        boxes.append((x, y, z))


def calc_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    # sqrt is unnessary since they are proportional
    return ((a[0] - b[0]) ** 2) + ((a[1] - b[1]) ** 2) + ((a[2] - b[2]) ** 2)


# distance tuple with box indexes
distances: list[tuple[float, int, int]] = []

for i, box1 in enumerate(boxes):
    for j in range(i + 1, len(boxes)):
        dist = calc_dist(box1, boxes[j])
        distances.append((dist, i, j))

distances.sort()
# print(*distances, sep="\n")


# Disjont Set Union (Union-Find)
class DSU:
    def __init__(self, n: int) -> None:
        self.parent: list[int] = list(range(n))
        self.size: list[int] = [1] * n

    # Find the root parent
    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        a, b = self.find(a), self.find(b)

        if a == b:
            return False

        if self.size[a] < self.size[b]:
            a, b = b, a

        self.parent[b] = a
        self.size[a] += self.size[b]
        self.size[b] = 0

        return True


dsu = DSU(len(boxes))

for _, a, b in distances[:CONNECTIONS]:
    r = dsu.union(a, b)
    # print(f"{'*' if not r else ''}{a, b}{dsu.size[a], dsu.size[b]}: {dsu.parent} ")


parent_sizes = [dsu.size[i] for i in range(len(boxes)) if dsu.parent[i] == i]
sizes = sorted(parent_sizes, reverse=True)


print(sizes[:3])
print(f"Total: {sizes[0] * sizes[1] * sizes[2]}")
# print(dsu.parent)
# print(dsu.size)
