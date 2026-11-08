import math


class JunctionBox():
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"({self.x}, {self.y}, {self.z})"


# JunctionBox

class Graph():
    def __init__(self):
        self._graph = {}

    def add_node(self, node):
        if node not in self._graph:
            self._graph[node] = {}

    def add_edge(self, node1, node2, weight):
        self.add_node(node1)
        self.add_node(node2)

        self._graph[node1][node2] = (weight, False)
        self._graph[node2][node1] = (weight, False)

    def connect_closest(self, iter):
        print("Creating weight list...")
        lst = [(weight, node1, node2)
               for node1, connects in self._graph.items()
               for node2, (weight, is_connected) in connects.items()
               if id(node1) < id(node2)
               ]

        print("Removing Duplicates...")
        # Remove Duplicates
        # unique_lst = []
        # for item in lst:
        #     is_found = False
        #     for u in unique_lst:
        #         if u[1] == item[1] and u[2] == item[2]:
        #             is_found = True
        #         if u[1] == item[2] and u[2] == item[1]:
        #             is_found = True
        #     if not is_found:
        #         unique_lst.append(item)

        print("Sorting List...")
        closest = sorted(lst, key=lambda x: x[0])

        print("Assign circut")
        for i in range(iter):
            weight = closest[i][0]
            n1 = closest[i][1]
            n2 = closest[i][2]
            self._graph[n1][n2] = (weight, True)
            self._graph[n2][n1] = (weight, True)

        # for node1, connects in self._graph.items():
        #     for node2, (weight, is_connected) in connects.items():
        #         if is_connected:
        #             continue
        #         if closest is None:
        #             closest = (node1, node2)
        #             closest_dist = weight
        #             continue
        #         if weight < closest_dist:
        #             closest = (node1, node2)
        #             closest_dist = weight
        #             continue
        # self._graph[closest[0]][closest[1]] = (closest_dist, True)
        # self._graph[closest[1]][closest[0]] = (closest_dist, True)

    def print(self):
        for node1, connects in self._graph.items():
            print(f"{node1}")
            for node2, con in connects.items():
                print(f"    {node2} - {con[0]} - {con[1]}")

    def get_circuts(self):
        circuts = []
        for node1, connects in self._graph.items():
            for node2, con in connects.items():
                if not con[1]:
                    continue

                is_found = False
                for circut in circuts:
                    if node1 in circut or node2 in circut:
                        circut.add(node1)
                        circut.add(node2)
                        is_found = True
                if not is_found:
                    s = set()
                    s.add(node1)
                    s.add(node2)
                    circuts.append(s)
        return circuts


def calc_dist(junc1: JunctionBox, junc2: JunctionBox) -> float:
    return math.sqrt(((junc1.x-junc2.x)**2) +
                     ((junc1.y-junc2.y)**2) +
                     ((junc1.z-junc2.z)**2))


boxes = []

with open("./test.txt", "r", encoding="utf8") as file:
    for line in file:
        x, y, z = line.split(",")

        boxes.append(JunctionBox(int(x), int(y), int(z)))


print("Creating Junction Box Graph...")
graph = Graph()
for box1 in boxes:
    for box2 in boxes:
        if box1 == box2:
            continue
        graph.add_edge(box1, box2, calc_dist(box1, box2))

print("Connecting Closest Pair...")
graph.connect_closest(10)

circuts = graph.get_circuts()
sizes = []
for c in circuts:
    sizes.append(len(c))
sizes = sorted(sizes, reverse=True)

total = 1
for i in range(3):
    total *= sizes[i]

print(f"Circuts: {circuts}")
print(f"Sizes: {sizes}")
print(f"Total: {total}")
