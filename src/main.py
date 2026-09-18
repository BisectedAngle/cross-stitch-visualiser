import pygame

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
YELLOW = (255,255,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

# E, W, NE, NW, N, SE, SW, S
# pixel_directions = [(0,1),(0,-1),(-1,1),(-1,-1),(-1,0),(1,1),(1,-1),(1,0)]

# E, W, N, NE, NW, S, SE, SW
pixel_directions = [(0,1),(0,-1),(-1,0),(-1,1),(-1,-1),(1,0),(1,1),(1,-1)]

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

                # Get the coordinates and size of the rectangle
                rect = pygame.Rect(
                    y*self.cell_size+self.left_margin,
                    x*self.cell_size+self.top_margin,
                    self.cell_size,
                    self.cell_size)

                # Draw the coloured pixels
                if self.grid[x][y]:
                    pygame.draw.rect(self.screen,RED,rect)
                    coordinate = (x,y)
                    graph[coordinate]=[]

                    # TODO: Algo idea: Iterate the grid every other pixel. When you detect a neighbouring pixel
                    # Update the graph list for both adjacent pixels

                    # Simultaneously develop the graph for neighbouring pixels
                    for direction in pixel_directions:
                        target = tuple(a+b for a,b in zip(coordinate,direction))
                        if target[0]>=0 and target[0]<self.rows and target[1]>=0 and target[1]<self.cols:
                            if self.grid[target[0]][target[1]]:
                                graph[coordinate].append(target)
                else:
                    pygame.draw.rect(self.screen,WHITE,rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)      # Draw the outline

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
    
    def update_board(self):
        pygame.display.flip()
        pygame.time.wait(150) 
    
#=======================================================

    def crossroadAlgorithm(self, graph, starting):
        if not self.grid[starting[0]][starting[1]]:
            print("Starting pixel not in path")
            return 

        curr = starting
        stack = [curr]
        path = [curr]

        self.grid[curr[0]][curr[1]]+=1

        while graph[curr]:
            self.fill_cell(curr,YELLOW)

            # Kill all adj half stitches
            while graph[curr] and self.grid[graph[curr][0][0]][graph[curr][0][1]] != 1:
                graph[curr].pop(0)

            if graph[curr]:
                curr = graph[curr].pop(0)

                self.fill_cell(curr,BLUE)
                self.grid[curr[0]][curr[1]] += 1
                stack.append(curr)
                path.append(curr)
                self.update_board()

            
            else:
                backwards = True
                
                while backwards:
                        
                    if not stack:
                        break

                    back = stack[-1]
                    
                    while graph[back] and self.grid[graph[back][0][0]][graph[back][0][1]] >= 2:
                        graph[back].pop(0)
                    
                    if graph[back]:
                        curr = back
                        backwards = False
                        self.fill_cell(curr,BLUE)
                        self.update_board()

                    else:
                        self.fill_cell(back, BLUE)
                        self.grid[back[0]][back[1]] += 1
                        stack.pop()
                        path.append(back)
                        self.update_board()
                        self.fill_cell(back, GREEN) 
        
        return path
    

#=======================================================


GRID = [[1 for _ in range(3)] for _ in range(3)]

GRID = [[0,0,1,1,0],
        [0,0,1,0,0],
        [1,1,0,0,0],
        [1,1,1,1,1]]

graph = {}

def print_grid(grid):
    for row in grid:
        print(row)

def main():
    pygame.init()
    board = Board(GRID, cell_size=30, left_margin=15, right_margin=15, top_margin=15, bottom_margin=75)
    graph = board.drawGrid()
    
    
    playing = True
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
        
        if playing:
            print(board.crossroadAlgorithm(graph,(2,0)))
            print_grid(GRID)
            playing = False

        board.update_board()

    pygame.quit()

if __name__ == "__main__":
    main()