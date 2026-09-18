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

class Button():
    def __init__(self, screen, width, length, position):
        self.screen = screen
        self.width = width
        self.length = length
        self.position = position

        self.hitbox = pygame.Rect(
                    self.position[0], self.position[1],
                    self.width,
                    self.length)

    def draw_button(self):
        pygame.draw.rect(self.screen,RED,self.hitbox)
        pass
    


class Board:
    def __init__(self, grid, cell_size=15, left_margin=0, right_margin=0, top_margin=0, bottom_margin=0, delay_ms=150):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.cell_size = cell_size
        self.width = self.cols * cell_size
        self.height = self.rows * cell_size
        self.delay_ms = delay_ms

        self.graph = {}
        self.stack = []
        self.path = []

        self.left_margin = left_margin
        self.right_margin = right_margin
        self.top_margin = top_margin
        self.bottom_margin = bottom_margin

        self.screen = pygame.display.set_mode((self.width+left_margin+right_margin,self.height+top_margin+bottom_margin))
        pygame.display.set_caption("Grid Board")

        self.button = Button(self.screen, 30, 20, (left_margin, cell_size*self.rows+top_margin+15))


    def drawGrid(self):
        self.screen.fill(WHITE)

        self.button.draw_button()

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
                    self.graph[coordinate]=[]

                    # TODO: Algo idea: Iterate the grid every other pixel. When you detect a neighbouring pixel
                    # Update the graph list for both adjacent pixels

                    # Simultaneously develop the graph for neighbouring pixels
                    for direction in pixel_directions:
                        target = tuple(a+b for a,b in zip(coordinate,direction))
                        if target[0]>=0 and target[0]<self.rows and target[1]>=0 and target[1]<self.cols:
                            if self.grid[target[0]][target[1]]:
                                self.graph[coordinate].append(target)
                else:
                    pygame.draw.rect(self.screen,WHITE,rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)      # Draw the outline

    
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
        pygame.time.wait(self.delay_ms) 
    
#=======================================================

    def crossroadAlgorithm(self, starting):
        if not self.grid[starting[0]][starting[1]]:
            print("Starting pixel not in path")
            return 

        graph = self.graph  # So I don't need to keep writing self.graph
        curr = starting

        if self.grid[curr[0]][curr[1]] == 1:
            self.stack = [curr]
            self.path = [curr]
            self.grid[curr[0]][curr[1]] += 1  # Mark the starting coordinate as a half stitch

        while graph[curr]:
            self.fill_cell(curr,YELLOW)

            # Pop all adjacent full stitches
            while graph[curr] and self.grid[graph[curr][0][0]][graph[curr][0][1]] > 1:
                graph[curr].pop(0)

            if graph[curr]:
                curr = graph[curr].pop(0)

                self.fill_cell(curr,BLUE)
                self.grid[curr[0]][curr[1]] += 1
                self.stack.append(curr)
                self.path.append(curr)
                self.update_board()

            else:
                self.fill_cell(curr,BLUE)
                self.update_board()
                return curr
            
        else:
            backwards = True
            while backwards:
                    
                if not self.stack:
                    break

                back = self.stack[-1]
                
                while graph[back] and self.grid[graph[back][0][0]][graph[back][0][1]] >= 2:
                    graph[back].pop(0)
                
                if graph[back]:
                    curr = back
                    backwards = False
                    self.fill_cell(curr,BLUE)
                    self.update_board()
                    return curr

                else:
                    self.fill_cell(back, BLUE)
                    self.grid[back[0]][back[1]] += 1
                    self.stack.pop()
                    self.path.append(back)
                    self.update_board()
                    self.fill_cell(back, GREEN) 

    

#=======================================================


# GRID = [[1 for _ in range(10)] for _ in range(10)]

GRID = [[1,1,1,1,1],
        [1,0,1,0,0],
        [1,0,1,0,0],
        [1,0,1,1,1]]

graph = {}

def print_grid(grid):
    for row in grid:
        print(row)

def main():
    pygame.init()
    board = Board(GRID, cell_size=15, left_margin=15, right_margin=15, top_margin=15, bottom_margin=75, delay_ms=200)
    board.drawGrid()
    
    playing = True
    running = True

    starting_point = (0,0)
    pause_point = starting_point
    board.fill_cell(starting_point,BLUE)
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: 

                    if board.button.hitbox.collidepoint(event.pos):
                        playing = True
                        if playing and pause_point:     # To prevent button when grid is fully coloured
                            pause_point = board.crossroadAlgorithm((pause_point))
                            print(pause_point)
                            playing = False

        board.update_board()

    pygame.quit()

if __name__ == "__main__":
    main()