from generate_maze import *
from time import time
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

class Player(Cell):
    def __init__(self, x, y, size, color):
        super().__init__(x, y, size, color)
        self.time_press_up = time()
        self.time_press_down = time()
        self.time_press_left = time()
        self.time_press_right = time()
        self.is_pressed_up = False
        self.is_pressed_down = False
        self.is_pressed_left = False
        self.is_pressed_right = False

    def convert_cords_to_rows_and_cols(self):
        index_column = int(self.rect.x // SIZE_CELL)
        index_row = int(self.rect.y // SIZE_CELL)
        return index_row, index_column

    def update(self, maze):
        index_row, index_column = self.convert_cords_to_rows_and_cols()
        time_current = time()
        if time_current - self.time_press_left  >= DELAY_TIME:
            self.is_pressed_left = False
            self.time_press_left = time_current
        if time_current - self.time_press_right  >= DELAY_TIME:
            self.is_pressed_right = False
            self.time_press_right = time_current
        if time_current - self.time_press_up  >= DELAY_TIME:
            self.is_pressed_up = False
            self.time_press_up = time_current
        if time_current - self.time_press_down  >= DELAY_TIME:
            self.is_pressed_down = False
            self.time_press_down = time_current
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and not self.is_pressed_left:
            if index_column > 0 and maze[index_row][index_column - 1] == '.':
                self.rect.x -= SIZE_CELL
                self.is_pressed_left = True
        if keys[pygame.K_RIGHT] and not self.is_pressed_right:
            if index_column < len(maze[index_row]) - 1 and maze[index_row][index_column + 1] == '.':
                self.rect.x += SIZE_CELL
                self.is_pressed_right = True
        if keys[pygame.K_UP] and not self.is_pressed_up:
            if index_row > 0 and maze[index_row - 1][index_column] == '.':
                self.rect.y -= SIZE_CELL
                self.is_pressed_up = True
        if keys[pygame.K_DOWN] and not self.is_pressed_down:
            if index_row < len(maze) - 1 and maze[index_row + 1][index_column] == '.':
                self.rect.y += SIZE_CELL
                self.is_pressed_down = True

    def check_win(self):
        index_row, index_column = self.convert_cords_to_rows_and_cols()
        return [index_row, index_column] == FINISH_CELL
