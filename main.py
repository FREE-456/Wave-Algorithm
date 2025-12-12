from UI import Grid
from consts import *
import pygame

pygame.init()

clock = pygame.time.Clock()
window = pygame.display.set_mode((WIDTH_SCREEN, HEIGHT_SCREEN))

check_time = 0
grid = Grid(AMOUNT_CELLS_H, AMOUNT_CELLS_V)
grid.fill_grid()

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    check_time += 1
    window.fill(pygame.color.THECOLORS["black"])
    grid.draw(window)
    if check_time >= FPS * WAIT_TIME:
        grid.draw_path(window)
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()
