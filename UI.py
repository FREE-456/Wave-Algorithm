from generate_maze import *
import pygame

class Cell:
    def __init__(self, x, y, size, color):
        self.color = color
        self.rect = pygame.Rect(x, y, size, size)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


class Grid:
    def __init__(self, amount_cells_h, amount_cells_v):
        self.amount_cells_h = amount_cells_h
        self.amount_cells_v = amount_cells_v
        self.grid = []
        self.color_start = COLOR_START_CELL
        self.color_finish = COLOR_FINISH_CELL
        self.color_path = COLOR_PATH_CELL
        self.color_cell = COLOR_CELL
        self.path, self.maze = get_path()

    def fill_grid(self):
        x = 0
        y = 0
        for i in range(self.amount_cells_v):
            self.grid.append([])
            for j in range(self.amount_cells_h):
                color = "white" if self.maze[i][j] == '.' else "black"
                self.grid[i].append(Cell(x, y, SIZE_CELL, pygame.color.THECOLORS[color]))
                x += SIZE_CELL
            y += SIZE_CELL
            x = 0

    def draw(self, screen):
        for row in self.grid:
            for cell in row:
                cell.draw(screen)

        pygame.draw.rect(screen, self.color_start, self.grid[START_CELL[0]][START_CELL[1]].rect)
        pygame.draw.rect(screen, self.color_finish, self.grid[FINISH_CELL[0]][FINISH_CELL[1]].rect)

    def draw_path(self, screen):
        for cell in self.path:
            square = pygame.Rect(cell[1] * SIZE_CELL, cell[0] * SIZE_CELL , SIZE_CELL, SIZE_CELL)
            pygame.draw.rect(screen, self.color_cell, square, 2)
