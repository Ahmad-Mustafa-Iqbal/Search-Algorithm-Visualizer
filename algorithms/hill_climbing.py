import pygame

def h(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def hill_climbing(draw, grid, start, end):
    current = start
    came_from = {}
    
    while current != end:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        neighbors = current.neighbors
        if not neighbors:
            return False

        best_neighbor = None
        best_h = float('inf')

        for neighbor in neighbors:
            score = h(neighbor.get_pos(), end.get_pos())
            if score < best_h:
                best_h = score
                best_neighbor = neighbor

        
        if best_neighbor and best_h < h(current.get_pos(), end.get_pos()):
            came_from[best_neighbor] = current
            current = best_neighbor
            current.make_open()
            draw()
            if current != start:
                current.make_closed()
        else:

            return False

        if current == end:
            reconstruct_path(came_from, end, draw)
            end.make_end()
            return True

    return False

def reconstruct_path(came_from, current, draw):
    while current in came_from:
        current = came_from[current]
        current.make_path()
        draw()
