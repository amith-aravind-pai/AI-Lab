import heapq


graph = {
    'A': [('B', 1), ('C', 2)],
    'B': [('E', 6), ('D', 4)],
    'C': [('F', 3), ('G', 2)],
    'D': [('E',7)],
    'E': [],
    'F': [('H', 1)],
    'G': [('H', 2)],
    'H': [],
}

heuristics = {
    'A': 5,
    'B': 3,
    'C': 4,
    'D': 2,
    'E': 6,
    'F': 3,
    'G': 1,
    'H': 0,
}

def a_star_search(start, goal):
    open_set = []
    heapq.heappush(open_set, (heuristics[start], 0, start, [start]))
    
    visited_order = []
    
    while open_set:
        f, g, node, path = heapq.heappop(open_set)
        
        if node in visited_order:
            continue
        visited_order.append(node)
        
        if node == goal:
            return True, visited_order, path, g
            
        for neighbor, cost in graph.get(node, []):
            if neighbor not in visited_order:
                g_neighbor = g + cost
                f_neighbor = g_neighbor + heuristics.get(neighbor, 0)
                heapq.heappush(open_set, (f_neighbor, g_neighbor, neighbor, path + [neighbor]))
                
    return False, visited_order, [], 0

# Execute search
found, visited, path, cost = a_star_search('A', 'H')
print(f"Correct A* Traversal Sequence   : {' -> '.join(visited)}")
print(f"Correct A* Optimal Path Found  : {' -> '.join(path)} (Path Cost: {cost})")