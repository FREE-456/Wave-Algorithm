from time import time
from UI import Grid, Player
from consts import *
import pygame

pygame.init()

clock = pygame.time.Clock()
window = pygame.display.set_mode((WIDTH_SCREEN, HEIGHT_SCREEN))

left_time = WAIT_TIME
current_time = time()

color_title = MANY_TIME_COLOR
font_style = pygame.font.SysFont("comicsans", 50)
title_time = font_style.render(str(left_time), True, color_title)

title_win = font_style.render("WIN", True, COLOR_WIN_TEXT)

grid = Grid(AMOUNT_CELLS_H, AMOUNT_CELLS_V)
grid.fill_grid()

player = Player(START_CELL[1] * SIZE_CELL, START_CELL[0] * SIZE_CELL, SIZE_CELL, PLAYER_COLOR)

finish = False
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    new_time = time()
    if new_time - current_time >= 1 and left_time > 0 and not finish:
        current_time = new_time
        left_time -= 1
        if left_time <= WAIT_TIME * 0.3:
            color_title = LITTLE_TIME_COLOR
        title_time = font_style.render(str(left_time), True, color_title)
    window.fill(pygame.color.THECOLORS["black"])
    grid.draw(window)
    if left_time > 0 and not finish:
        player.update(grid.maze)
        player.draw(window)

    window.blit(title_time, (10, 10))
    if left_time == 0:
        grid.draw_path(window)
    if player.check_win():
        finish = True
        window.blit(title_win, (WIDTH_SCREEN - 150, 10))
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()
