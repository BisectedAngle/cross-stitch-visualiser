import pygame

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
YELLOW = (255,255,0)

# E, W, NE, NW, N, SE, SW, S
pixel_directions = [(0,1),(0,-1),(-1,1),(-1,-1),(-1,0),(1,1),(1,-1),(1,0)]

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

        for x in range(self.rows):
            for y in range(self.cols):
                rect = pygame.Rect(
                    y*self.cell_size+self.left_margin,
                    x*self.cell_size+self.top_margin,
                    self.cell_size,
                    self.cell_size)

                if self.grid[x][y]:
                    pygame.draw.rect(self.screen,RED,rect)
                    coordinate = (x,y)
                    graph[coordinate]=[]

                    for direction in pixel_directions:
                        target = tuple(a+b for a,b in zip(coordinate,direction))
                        if target[0]>=0 and target[0]<self.rows and target[1]>=0 and target[1]<self.cols:
                            if self.grid[target[0]][target[1]]:
                                graph[coordinate].append(target)
                else:
                    pygame.draw.rect(self.screen,WHITE,rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)

        return graph
    
    def fill_cell(self,coordinate,colour):
        rect = pygame.Rect(
            coordinate[1] * self.cell_size + self.left_margin,
            coordinate[0] * self.cell_size + self.top_margin,
            self.cell_size,
            self.cell_size
        )

        pygame.draw.rect(self.screen,colour,rect)
        pygame.draw.rect(self.screen,BLACK,rect,1)

    def update(self):
        pygame.display.flip()
    
#=======================================================

def crossroadAlgorithm(grid, board, graph, starting):
    curr = starting
    stack = [curr]
    path = [curr]

    board.fill_cell(curr,YELLOW)
    grid[curr[0]][curr[1]]+=1

    while len(graph[curr])>=1:
        # Kill all adj half stitches
        while graph[curr] and grid[graph[curr][0][0]][graph[curr][0][1]] != 1:
            graph[curr].pop(0)

        if len(graph[curr]) >= 1:
            curr = graph[curr].pop(0)
        else:
            return

        print(curr)
        board.fill_cell(curr,YELLOW)
        grid[curr[0]][curr[1]]+=1
        stack.append(curr)
        path.append(curr)
        print(path)
    
    

#=======================================================

GRID = [[0,0,1,0,1],
        [1,1,0,0,1],
        [1,1,1,1,0]]

GRID = [[1,1,1,1,1],
        [1,1,1,1,1],
        [1,1,1,1,1]]

graph = {}

def main():
    pygame.init()
    board = Board(GRID, cell_size=15, left_margin=15, right_margin=15, top_margin=15, bottom_margin=75)

    graph = board.drawGrid()
    print(graph)

    player = 1

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
        
        if player == 1:
            crossroadAlgorithm(GRID,board,graph,(2,0))
            player += 1

        board.update()

    pygame.quit()

if __name__ == "__main__":
    main()