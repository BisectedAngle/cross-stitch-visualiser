import pygame

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)

GRID = [[0,1,0,0,0],
        [0,1,0,0,0],
        [0,1,1,0,0],
        [0,0,1,0,0],
        [0,0,1,1,1]]

class Board:
    def __init__(self, rows, cols, cell_size=15, left_margin=0, right_margin=0, top_margin=0, bottom_margin=0):
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.width = cols * cell_size
        self.height = rows * cell_size

        self.left_margin = left_margin
        self.right_margin = right_margin
        self.top_margin = top_margin
        self.bottom_margin = bottom_margin

        self.screen = pygame.display.set_mode((self.width+left_margin+right_margin,self.height+top_margin+bottom_margin))
        pygame.display.set_caption("Grid Board")

    def drawGrid(self):
        self.screen.fill(WHITE)

        # for x in range(self.left_margin, self.width+self.left_margin, self.cell_size):
        #     for y in range(self.top_margin, self.height+self.top_margin, self.cell_size):
        #         rect = pygame.Rect(x,y,self.cell_size,self.cell_size)
        
        for x in range(self.cols):
            for y in range(self.rows):
                rect = pygame.Rect(
                    y*self.cell_size+self.left_margin,
                    x*self.cell_size+self.top_margin,
                    self.cell_size,
                    self.cell_size)

                if GRID[x][y]:
                    pygame.draw.rect(self.screen,RED,rect)
                else:
                    pygame.draw.rect(self.screen,WHITE,rect)
                
                
                pygame.draw.rect(self.screen, BLACK, rect, 1)
    
    def fill_cell(self,row,col,colour):
        rect = pygame.Rect(
            col * self.cell_size + self.left_margin,
            row * self.cell_size + self.top_margin,
            self.cell_size,
            self.cell_size
        )
        pygame.draw.rect(self.screen,colour,rect)
        pygame.draw.rect(self.screen,BLACK,rect,1)

    def update(self):
        pygame.display.flip()
    
#=======================================================

def main():
    pygame.init()
    board = Board(rows=5, cols=5, cell_size=15, left_margin=15, right_margin=50, top_margin=15, bottom_margin=75)
    board.drawGrid()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
        
        board.update()

    pygame.quit()

if __name__ == "__main__":
    main()
