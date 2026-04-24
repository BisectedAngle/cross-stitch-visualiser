import pygame

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)

# E, W, NE, NW, N, SE, SW, S
pixel_directions = [(1,0),(-1,0),(1,-1),(-1,-1),(0,-1),(1,1),(-1,1),(0,1)]

class Board:
    def __init__(self, grid, cell_size=15, left_margin=0, right_margin=0, top_margin=0, bottom_margin=0):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.cell_size = cell_size
        self.width = self.cols * cell_size
        self.height = self.rows * cell_size

        self.left_margin = left_margin
        self.right_margin = right_margin
        self.top_margin = top_margin
        self.bottom_margin = bottom_margin

        self.screen = pygame.display.set_mode((self.width+left_margin+right_margin,self.height+top_margin+bottom_margin))
        pygame.display.set_caption("Grid Board")

    

    def drawGrid(self):
        self.screen.fill(WHITE)
        graph = {}

        for x in range(self.cols):
            for y in range(self.rows):
                rect = pygame.Rect(
                    y*self.cell_size+self.left_margin,
                    x*self.cell_size+self.top_margin,
                    self.cell_size,
                    self.cell_size)

                if self.grid[x][y]:
                    pygame.draw.rect(self.screen,RED,rect)
                    coordinate = (x,y)
                    print(coordinate)
                    graph[coordinate]=[]

                    for direction in pixel_directions:
                        target = tuple(a+b for a,b in zip(coordinate,direction))
                        if target[0]>=0 and target[0]<self.rows and target[1]>=0 and target[1]<self.rows:
                            if self.grid[target[0]][target[1]]:
                                graph[coordinate].append(target)
                else:
                    pygame.draw.rect(self.screen,WHITE,rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)

        return graph
    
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


# E, W, NE, NW, N, SE, SW, S
# def makeGraph(grid):
#     pixel_directions = [(1,0),(-1,0),(1,-1),(-1,-1),(0,-1),(1,1),(-1,1),(0,1)]
#     for x in range(len(grid)):
#         for y in range(len(grid[0])):
            
#             if grid[x][y]:
#                 for direction in pixel_directions:
#                     coordinate = (x,y)
#                     target = tuple(a+b, for a,b in zip(coordinate,direction))


GRID = [[0,0,1],
        [1,1,0],
        [1,1,1]]

graph = {}

def main():
    pygame.init()
    board = Board(GRID, cell_size=15, left_margin=15, right_margin=15, top_margin=15, bottom_margin=75)
    graph = board.drawGrid()
    print(graph)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
        
        board.update()

    pygame.quit()

if __name__ == "__main__":
    main()
