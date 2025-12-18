import pygame
import sys
import os
from grid import make_grid, draw, get_clicked_pos
from menu import Menu, Instructions, Button
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ids import ids
from algorithms.ucs import ucs
from algorithms.astar import astar
from algorithms.hill_climbing import hill_climbing
from algorithms.genetic import genetic_algorithm
from algorithms.csp import csp

WIDTH = 600
os.environ['SDL_VIDEO_CENTERED'] = '1'
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("Search Algorithm Visualizer")

pygame.font.init()

def run_algo(algo_tag, draw_func, grid, start, end):
    if algo_tag == "BFS":
        return bfs(draw_func, grid, start, end)
    elif algo_tag == "DFS":
        return dfs(draw_func, grid, start, end)
    elif algo_tag == "IDS":
        return ids(draw_func, grid, start, end)
    elif algo_tag == "UCS":
        return ucs(draw_func, grid, start, end)
    elif algo_tag == "ASTAR":
        return astar(draw_func, grid, start, end)
    elif algo_tag == "HILL":
        return hill_climbing(draw_func, grid, start, end)
    elif algo_tag == "GENETIC":
        return genetic_algorithm(draw_func, grid, start, end)
    elif algo_tag == "CSP":
        return csp(draw_func, grid, start, end)
    return False

def draw_message(win, text):

    font = pygame.font.SysFont('comicsans', 25)
    text_surf = font.render(text, 1, (255, 0, 0))
    
    rect_width = text_surf.get_width() + 20
    rect_height = text_surf.get_height() + 20
    rect_x = (WIDTH - rect_width) // 2
    rect_y = (WIDTH - rect_height) // 2
    
    pygame.draw.rect(win, (255, 255, 255), (rect_x, rect_y, rect_width, rect_height))
    pygame.draw.rect(win, (0, 0, 0), (rect_x, rect_y, rect_width, rect_height), 2)
    win.blit(text_surf, (rect_x + 10, rect_y + 10))

def main(win, width):
    ROWS = 40
    grid = make_grid(ROWS, width)

    start = None
    end = None
    
    menu = Menu(WIDTH, WIDTH)
    instructions_screen = Instructions(WIDTH, WIDTH)
    
    current_state = "MENU" 
    selected_algo = None
    
    error_msg = None
    error_timer = 0
    
    algo_name_map = {
        "BFS": "Breadth First Search",
        "DFS": "Depth First Search",
        "IDS": "Iterative Deepening",
        "UCS": "Uniform Cost Search",
        "ASTAR": "A* Search",
        "HILL": "Hill Climbing",
        "GENETIC": "Genetic Algorithm",
        "CSP": "Constraint Satisfaction"
    }

    run = True
    while run:
        if current_state == "MENU":
            menu.draw(win)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    action = menu.handle_click(pos)
                    if action == "INSTRUCTIONS":
                        current_state = "INSTRUCTIONS"
                    elif action:
                        selected_algo = action
                        current_state = "GRID"
                
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1: selected_algo = "BFS"; current_state = "GRID"
                    if event.key == pygame.K_2: selected_algo = "DFS"; current_state = "GRID"
                    if event.key == pygame.K_3: selected_algo = "IDS"; current_state = "GRID"
                    if event.key == pygame.K_4: selected_algo = "UCS"; current_state = "GRID"
                    if event.key == pygame.K_5: selected_algo = "ASTAR"; current_state = "GRID"
                    if event.key == pygame.K_6: selected_algo = "HILL"; current_state = "GRID"
                    if event.key == pygame.K_7: selected_algo = "GENETIC"; current_state = "GRID"
                    if event.key == pygame.K_8: selected_algo = "CSP"; current_state = "GRID"
        
        elif current_state == "INSTRUCTIONS":
            instructions_screen.draw(win)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    action = instructions_screen.handle_click(pos)
                    if action == "BACK":
                        current_state = "MENU"

        elif current_state == "GRID":
            draw(win, grid, ROWS, width)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    if pygame.mouse.get_pressed()[0]:
                        row, col = get_clicked_pos(pos, ROWS, width)
                        if row < ROWS and col < ROWS:
                            node = grid[row][col]
                            if not start and node != end:
                                start = node
                                start.make_start()
                            elif not end and node != start:
                                end = node
                                end.make_end()
                            elif node != end and node != start:
                                node.make_barrier()
                    elif pygame.mouse.get_pressed()[1]: # Middle Mouse Button
                        row, col = get_clicked_pos(pos, ROWS, width)
                        if row < ROWS and col < ROWS:
                            node = grid[row][col]
                            if node != start and node != end:
                                node.make_weight()
                    elif pygame.mouse.get_pressed()[2]:
                        row, col = get_clicked_pos(pos, ROWS, width)
                        if row < ROWS and col < ROWS:
                            node = grid[row][col]
                            node.reset()
                            if node == start:
                                start = None
                            elif node == end:
                                end = None

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_c:
                        start = None
                        end = None
                        grid = make_grid(ROWS, width)
                        error_msg = None
                    
                    if event.key == pygame.K_m:
                        current_state = "MENU"
                        error_msg = None

                    if event.key == pygame.K_SPACE and start and end:
                        for row in grid:
                            for node in row:
                                node.update_neighbors(grid)
                        
                        def draw_wrapper():
                            draw(win, grid, ROWS, width)
                            pygame.display.update()

                        if not run_algo(selected_algo, draw_wrapper, grid, start, end):
                            error_msg = f"{algo_name_map.get(selected_algo, 'Algorithm')} Stuck/Failed"
                            error_timer = pygame.time.get_ticks()
                    
                    if event.key == pygame.K_1: selected_algo = "BFS"
                    if event.key == pygame.K_2: selected_algo = "DFS"
                    if event.key == pygame.K_3: selected_algo = "IDS"
                    if event.key == pygame.K_4: selected_algo = "UCS"
                    if event.key == pygame.K_5: selected_algo = "ASTAR"
                    if event.key == pygame.K_6: selected_algo = "HILL"
                    if event.key == pygame.K_7: selected_algo = "GENETIC"
                    if event.key == pygame.K_8: selected_algo = "CSP"

        if error_msg:
            if pygame.time.get_ticks() - error_timer < 2000:
                draw_message(win, error_msg)
            else:
                error_msg = None

        pygame.display.update()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main(WIN, WIDTH)
