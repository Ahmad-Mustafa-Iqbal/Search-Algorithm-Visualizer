import pygame

class Button:
    def __init__(self, x, y, width, height, text, color, text_color, action=None, font_size=30):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.text_color = text_color
        self.action = action
        self.font = pygame.font.SysFont('comicsans', font_size)

    def draw(self, win):
        pygame.draw.rect(win, self.color, self.rect)
        pygame.draw.rect(win, (0, 0, 0), self.rect, 2) 
        
        text_surf = self.font.render(self.text, 1, self.text_color)
        win.blit(text_surf, (self.rect.x + (self.rect.width - text_surf.get_width()) // 2, 
                             self.rect.y + (self.rect.height - text_surf.get_height()) // 2))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class Instructions:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.back_btn = Button(10, 50, 100, 40, "Back", (200, 200, 200), (0, 0, 0), "BACK")
        self.font = pygame.font.SysFont('comicsans', 24)
        self.title_font = pygame.font.SysFont('comicsans', 40)

    def draw(self, win):
        win.fill((255, 255, 255))
        self.back_btn.draw(win)
        
        title = self.title_font.render("Instructions", 1, (0, 0, 0))
        win.blit(title, ((self.width - title.get_width()) // 2, 60))

        lines = [
            ("Orange: Start Node", (255, 165, 0)),
            ("Turquoise: End Node", (64, 224, 208)),
            ("Black: Barrier/Wall", (0, 0, 0)),
            ("Green: Open Set (Nodes being considered)", (0, 255, 0)),
            ("Red: Closed Set (Nodes already visited)", (255, 0, 0)),
            ("Purple: Final Path", (128, 0, 128)),
            ("", (0, 0, 0)),
            ("Grid View Controls:", (0, 0, 0)),
            ("Left Click: Place Start, End, or Walls", (0, 0, 0)),
            ("Right Click: Remove nodes", (0, 0, 0)),
            ("SPACE / Run Button: Run the selected algorithm", (0, 0, 0)),
            ("C: Clear the grid", (0, 0, 0)),
            ("M: Return to Main Menu", (0, 0, 0)),
            ("1-8: Hotkeys to run specific algorithms", (0, 0, 0))
        ]
        start_y = 120   
        line_gap = 24  

        for i, (text, color) in enumerate(lines):
            text_surf = self.font.render(text, 1, color)
            win.blit(text_surf, (40, start_y + i * line_gap))

        


    def handle_click(self, pos):
        if self.back_btn.is_clicked(pos):
            return self.back_btn.action
        return None

class Menu:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.buttons = []
        self.setup_buttons()
        self.title_font = pygame.font.SysFont('comicsans', 50)

    def setup_buttons(self):

        BTN_COLOR = (200, 200, 200)
        TXT_COLOR = (0, 0, 0)
        
        btn_width = 300
        btn_height = 40
        start_y = 100
        gap = 50
        x = (self.width - btn_width) // 2

        algos = [
            ("Breadth First Search", "BFS"),
            ("Depth First Search", "DFS"),
            ("Iterative Deepening", "IDS"),
            ("Uniform Cost Search", "UCS"),
            ("A* Search", "ASTAR"),
            ("Hill Climbing", "HILL"),
            ("Genetic Algorithm", "GENETIC"),
            ("CSP", "CSP")
        ]

        for i, (name, tag) in enumerate(algos):
            y = start_y + i * gap
            btn = Button(x, y, btn_width, btn_height, name, BTN_COLOR, TXT_COLOR, tag)
            self.buttons.append(btn)
        
        inst_btn = Button(x, start_y + len(algos) * gap, btn_width, btn_height, "Instructions", (100, 100, 255), (255, 255, 255), "INSTRUCTIONS")
        self.buttons.append(inst_btn)

    def draw(self, win):
        win.fill((255, 255, 255))
        
        title = self.title_font.render("Select Search Algorithm", 1, (0, 0, 0))
        win.blit(title, ((self.width - title.get_width()) // 2, 20))  


        for btn in self.buttons:
            btn.draw(win)
        


    def handle_click(self, pos):
        for btn in self.buttons:
            if btn.is_clicked(pos):
                return btn.action
        return None
