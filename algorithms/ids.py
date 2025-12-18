import pygame

def ids(draw, grid, start, end):
    depth = 0
    max_depth = len(grid) * len(grid[0])
    while True:
        if depth > max_depth:
            return False
        visited = set()
        came_from = {}
        if dls(draw, grid, start, end, depth, visited, came_from):
            return True
        depth += 1
        for row in grid:
            for node in row:
                if not node.is_barrier() and not node.is_start() and not node.is_end():
                    node.reset()
        draw()

def dls(draw, grid, current, end, depth, visited, came_from):
    if depth < 0:
        return False
    
    if current == end:
        reconstruct_path(came_from, end, draw)
        end.make_end()
        return True

    visited.add(current)

    for neighbor in current.neighbors:
        if neighbor not in visited:
            came_from[neighbor] = current
            neighbor.make_open()
            draw()
            if dls(draw, grid, neighbor, end, depth - 1, visited, came_from):
                return True
            
    if current != end and not current.is_start():
        current.make_closed()
        
    return False

def reconstruct_path(came_from, current, draw):
    while current in came_from:
        current = came_from[current]
        current.make_path()
        draw()
