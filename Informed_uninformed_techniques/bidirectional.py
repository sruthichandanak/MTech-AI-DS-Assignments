# BIDIRECTIONAL SEARCH
# FROM START TO GOAL AND GOAL TO START
# WE NEED GRAPH REVERSAL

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

# Reverse Graph

def reverse(g):
    r = {}
    # Create empty list for every state
    for state in g:
        r[state] = []
    # Reverse every edge
    for state in g:
        for child in g[state]:
            r[child].append(state)

    return r


# Create reversed graph
reverse_graph = reverse(graph)

# Node data structure

class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost


# Expand forward

def expand(node):
    children = []
    for state in graph[node.state]:
        child = Node(state=state, parent=node, action=f"{node.state} -> {state}", path_cost=node.path_cost + 1)

        children.append(child)

    return children


# Expand backward

def expand_reverse(node):
    children = []
    for state in reverse_graph[node.state]:
        child = Node(state=state, parent=node, action=f"{node.state} -> {state}", path_cost=node.path_cost + 1)

        children.append(child)
    return children

# Get path

def get_path(node):
    path = []
    while node is not None:
        path.append(node.state)
        node = node.parent
    path.reverse()
    return path

# Bidirectional Search Function

def bidirectional(s, g):
    st_node = Node(s)
    g_node = Node(g)

    forward_frontier = [st_node]     # Forward frontier
    backward_frontier = [g_node]     # Backward frontier

    # Reached tables
    forward_reached = {s: st_node}
    backward_reached = {g: g_node}

    # Search until one frontier becomes empty
    while forward_frontier and backward_frontier:
        # Forward search

        node = forward_frontier.pop(0)
        print("Forward expanding:", node.state)
        for child in expand(node):
            # Check whether searches have met
            if child.state in backward_reached:
                return child, backward_reached[child.state]
            # Add new state
            if child.state not in forward_reached:
                forward_reached[child.state] = child
                forward_frontier.append(child)

        # Backward search

        node = backward_frontier.pop(0)
        print("Backward expanding:", node.state)
        for child in expand_reverse(node):
            # Check whether searches have met
            if child.state in forward_reached:
                return forward_reached[child.state], child
            # Add new state
            if child.state not in backward_reached:
                backward_reached[child.state] = child
                backward_frontier.append(child)


    return None


# Combine forward and backward paths

def get_bidirectional_path(forward_node, backward_node):
    # Path from start to meeting point
    forward_path = get_path(forward_node)
    # Path from goal to meeting point
    backward_path = get_path(backward_node)
    # Reverse it to get meeting point -> goal
    backward_path.reverse()
    # Remove duplicate meeting point
    return forward_path + backward_path[1:]


# Testing

result = bidirectional("A", "G")

if result is not None:
    forward_node, backward_node = result
    path = get_bidirectional_path(forward_node, backward_node)
    print("\nFinal Path:")
    print(path)
else:
    print("No path found")