# Depth Limited Search


# Graph
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["G"],
    "F": ["G"],
    "G": []
}

from collections import deque

# Node data structure

class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0, depth=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost
        self.depth = depth


def expand(node):
    children = []
    for state in graph[node.state]:
        child = Node(state = state, parent = node, action = f"{node.state} -> {state}", path_cost = node.path_cost + 1, depth = node.depth+1)
        children.append(child)
    return children


def get_path(node):
    path = []

    while node is not None:
        path.append(node.state)
        node = node.parent

    path.reverse()

    return path



# DLS Function

def dls(s, g, l): # s = start node and g = goal node
    # initialising start node
    st_node = Node(s)

    # checking if the start node is the goal node or not
    if s == g:
        return st_node
    
    # creating frontier queue

    frontier = deque([st_node])
    reached = {s}
    while frontier:
        print("Frontier: ",[node.state for node in frontier])
        node = frontier.pop()
        if node.depth < l:
            print("Expanding:", node.state)
            for child in expand(node):
                if child.state == g:
                    return child
                if child.state not in reached:
                    reached.add(child.state)
                    frontier.append(child)
    return None


def ids(s, g):

    for l in range(4):

        print("\nDepth limit:", l)

        result = dls(s, g, l)

        if result is not None:
            return result

    return None


result = ids("A", "G")

if result is not None:
    print("\nFinal path:", get_path(result))
else:
    print("No solution found")






    

