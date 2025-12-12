import random
from consts import *

def reverse(list_mas):
    reverse_list = []
    for i in range(len(list_mas) - 1, -1, -1):
        reverse_list.append(list_mas[i])
    return reverse_list

def generate_maze():
    maze = []
    for i in range(AMOUNT_CELLS_V):
        maze.append([])
        for k in range(AMOUNT_CELLS_H):
            if i == AMOUNT_CELLS_V - 1 or i == 0:
                maze[i].append('!')
            elif k == AMOUNT_CELLS_H - 1 or k == 0:
                maze[i].append('!')
            else:
                maze[i].append(random.choice(['.', '.', '!']))
    maze[len(maze) // 2 - 1][0] = '.'
    maze[1][-2] = '.'
    return maze

def generate_correct_maze():
    while True:
        maze = generate_maze()
        res = wave_algorithm(maze)
        if res:
            return res

def wave_algorithm(original_maze):
    maze = get_copy_maze(original_maze)
    cords = [len(maze) // 2 - 1, 0]
    cords_finish = [1, -2]
    can_go = True
    count = 0
    maze[cords[0]][cords[1]] = 0
    while maze[cords_finish[0]][cords_finish[1]] == '.' and can_go:
        can_go = False
        for i in range(len(maze)):
            for j in range(len(maze[i])):
                if maze[i][j] == count:
                    if j - 1 >= 0 and maze[i][j - 1] == '.':
                        maze[i][j - 1] = count + 1
                        can_go = True
                    if j + 1 <= len(maze[i]) - 1 and maze[i][j + 1] == '.':
                        maze[i][j + 1] = count + 1
                        can_go = True
                    if i + 1 <= len(maze) - 1 and maze[i + 1][j] == '.':
                        maze[i + 1][j] = count + 1
                        can_go = True
                    if i - 1 >= 0 and maze[i - 1][j] == '.':
                        maze[i - 1][j] = count + 1
                        can_go = True
        count += 1
    if maze[cords_finish[0]][cords_finish[1]] != '.':
        return [original_maze, maze]
    return False

def get_path():
    original, maze = generate_correct_maze()
    if not maze:
        return []
    path = list()
    cords_finish = [1, len(maze[0]) - 2]
    y = cords_finish[0]
    x = cords_finish[1]
    count = maze[y][x]
    while count != 0:
        path.append((y, x))
        count -= 1
        if y > 0 and maze[y - 1][x] == count:
            y -= 1
        elif x < len(maze[y]) - 1 and maze[y][x + 1] == count:
            x += 1
        elif y < len(maze) - 1 and maze[y + 1][x] == count:
            y += 1
        elif x > 0 and maze[y][x - 1] == count:
            x -= 1
    return reverse(path)[:-1], original

def get_copy_maze(maze):
    copy_maze = []
    for i in range(len(maze)):
        copy_maze.append([])
        for j in range(len(maze[i])):
            copy_maze[i].append(maze[i][j])
    return copy_maze
