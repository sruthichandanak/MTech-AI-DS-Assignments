# input graph

graph = {
    "A": [("B", 2), ("C", 5)],
    "B": [("D", 4), ("E", 1)],
    "C": [("F", 2)],
    "D": [],
    "E": [("G", 3)],
    "F": [("G", 1)],
    "G": []
}

# node data structure

class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost

# expand function

def expand(node):
    children = []
    for state, cost in graph[node.state]:
        child = Node(state = state, parent = node, action = f"{node.state} -> {state}", path_cost = node.path_cost + cost)
        children.append(child)
    return children

# Get path function

def get_path(node):
    path = []

    while node is not None:
        path.append(node.state)
        node = node.parent

    path.reverse()

    return path

# UNIFORM COST SEARCH   

import heapq  # priority queue
import itertools


def ucs(s, g):
    # Initial node
    st_node = Node(s)
    if s == g:
        return st_node

    # Counter to handle equal costs
    counter = itertools.count()

    # Priority queue
    frontier = []

    heapq.heappush(frontier, (st_node.path_cost, next(counter), st_node))

    # Reached stores the lowest cost found for each state
    reached = {s: st_node.path_cost}

    while frontier:
        # Remove node with lowest path cost
        _, _, node = heapq.heappop(frontier)

        print("Expanding:", node.state, "Cost:", node.path_cost)

        # Goal test when node is removed from frontier
        if node.state == g:
            return node

        # Expand current node
        for child in expand(node):
            if (child.state not in reached or child.path_cost < reached[child.state]):
                reached[child.state] = child.path_cost
                heapq.heappush(frontier,(child.path_cost,next(counter),child))

        # Show current frontier
        print(
            "Frontier:",
            [(cost, node.state) for cost, _, node in frontier]
        )
    return None

result = ucs("A", "G")
print(get_path(result))



