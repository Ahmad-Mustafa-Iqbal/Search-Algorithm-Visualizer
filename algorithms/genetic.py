import pygame
import random

def h(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def genetic_algorithm(draw, grid, start, end):

    
    POPULATION_SIZE = 50
    GENERATIONS = 200
    MUTATION_RATE = 0.1
    PATH_LENGTH = 200 

    population = []

    for _ in range(POPULATION_SIZE):
        path = [start]
        current = start
        for _ in range(PATH_LENGTH):
            if current.neighbors:
                current = random.choice(current.neighbors)
                path.append(current)
            else:
                break
        population.append(path)

    for generation in range(GENERATIONS):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        
        fitness_scores = []
        for path in population:
            last_node = path[-1]
            dist = h(last_node.get_pos(), end.get_pos())
            score = 1 / (dist + 1) 
            if last_node == end:
                score = 1000 
            fitness_scores.append(score)
            
            for node in path:
                if node != start and node != end:
                    node.make_open()
        
        draw()
        
        if 1000 in fitness_scores:
            best_idx = fitness_scores.index(1000)
            best_path = population[best_idx]
            for node in best_path:
                if node != start and node != end:
                    node.make_path()
            draw()
            end.make_end()
            return True

        total_fitness = sum(fitness_scores)
        probs = [f/total_fitness for f in fitness_scores]
        
        new_population = []
        for _ in range(POPULATION_SIZE):

            parent1 = random.choices(population, weights=probs)[0]
            parent2 = random.choices(population, weights=probs)[0]
            
            split = random.randint(0, min(len(parent1), len(parent2)) - 1)
            child = parent1[:split] + parent2[split:]
            
            if random.random() < MUTATION_RATE:
                mutate_idx = random.randint(0, len(child) - 1)
                if mutate_idx < len(child):
                    curr = child[mutate_idx]
                    child = child[:mutate_idx+1]
                    remaining = PATH_LENGTH - len(child)
                    for _ in range(remaining):
                        if curr.neighbors:
                            curr = random.choice(curr.neighbors)
                            child.append(curr)
                        else:
                            break
            
            new_population.append(child)
        
        population = new_population
        
        for row in grid:
            for node in row:
                if node.is_open() or node.is_closed():
                    node.reset()
                    
    return False
