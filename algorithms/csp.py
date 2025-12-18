import pygame
import sys


sys.setrecursionlimit(5000)

def csp(draw, grid, start, end):

    MAX_PATH_LENGTH = len(grid) * len(grid[0]) // 2 
    
    assignment = [start]
    visited = {start}
    

    if backtrack(draw, grid, start, end, assignment, visited, MAX_PATH_LENGTH, start):
        return True
        
    return False

def backtrack(draw, grid, current, end, assignment, visited, max_len, start):

    if current == end:
        return True

    if len(assignment) >= max_len:
        return False


    neighbors = get_ordered_neighbors(current, end, assignment, visited)

    for neighbor in neighbors:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()


        if neighbor != end and not has_valid_future_moves(neighbor, visited):
            continue  

        assignment.append(neighbor)
        visited.add(neighbor)
        neighbor.make_open()
        draw()

        if backtrack(draw, grid, neighbor, end, assignment, visited, max_len, start):
            neighbor.make_path()
            draw()
            return True

        assignment.pop()

        
        if neighbor != start and neighbor != end:
            neighbor.make_closed()
            draw()

    return False

def get_ordered_neighbors(current, end, assignment, visited):

    valid_neighbors = []
    
    for neighbor in current.neighbors:
        if neighbor not in visited and not neighbor.is_barrier():
            valid_neighbors.append(neighbor)
            
    scored_neighbors = []
    for n in valid_neighbors:
        dist = h(n.get_pos(), end.get_pos())
        
        turn_penalty = 0
        if len(assignment) >= 2:
            prev = assignment[-2]

            dx1, dy1 = current.row - prev.row, current.col - prev.col
            dx2, dy2 = n.row - current.row, n.col - current.col
            if (dx1, dy1) != (dx2, dy2):
                turn_penalty = 1 
        

        degree = 0
        for nn in n.neighbors:
            if nn not in visited and not nn.is_barrier():
                degree += 1
        
        score = dist + turn_penalty - (degree * 0.1)
        scored_neighbors.append((score, n))
    
    scored_neighbors.sort(key=lambda x: x[0])
    
    return [n for _, n in scored_neighbors]

def has_valid_future_moves(node, visited):

    for neighbor in node.neighbors:
        if neighbor not in visited and not neighbor.is_barrier():
            return True
    return False

def h(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)