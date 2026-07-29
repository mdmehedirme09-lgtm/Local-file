from graphics import Canvas
import random

# ------------------------
# SETTINGS
# ------------------------

ROWS = 21
COLS = 21

CELL_SIZE = 25

CANVAS_WIDTH = COLS * CELL_SIZE
CANVAS_HEIGHT = ROWS * CELL_SIZE


# ------------------------
# CREATE EMPTY MAZE
# ------------------------

def create_empty_maze():

    maze = []

    for r in range(ROWS):

        row = []

        for c in range(COLS):
            row.append('#')

        maze.append(row)

    return maze


# ------------------------
# DFS MAZE GENERATOR
# ------------------------

def dfs(maze, row, col):

    maze[row][col] = '.'

    directions = [
        (-2, 0),   # up
        (2, 0),    # down
        (0, -2),   # left
        (0, 2)     # right
    ]

    random.shuffle(directions)

    for dr, dc in directions:

        nr = row + dr
        nc = col + dc

        if 1 <= nr < ROWS - 1 and 1 <= nc < COLS - 1:

            if maze[nr][nc] == '#':

                wall_row = row + dr // 2
                wall_col = col + dc // 2

                maze[wall_row][wall_col] = '.'

                dfs(maze, nr, nc)


# ------------------------
# DRAW MAZE
# ------------------------

def draw_maze(canvas, maze):

    for row in range(ROWS):

        for col in range(COLS):

            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE

            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            cell = maze[row][col]

            if cell == '#':
                color = "black"

            elif cell == 'S':
                color = "yellow"

            elif cell == 'G':
                color = "green"

            else:
                color = "white"

            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                color,
                color
            )


# ------------------------
# DRAW MOUSE
# ------------------------

def draw_mouse(canvas):

    mouse_size = CELL_SIZE - 10

    mouse = canvas.create_oval(
        5,
        5,
        5 + mouse_size,
        5 + mouse_size,
        "blue"
    )

    return mouse


# ------------------------
# GRID → PIXEL
# ------------------------

def cell_to_pixel(row, col):

    x = col * CELL_SIZE + 5
    y = row * CELL_SIZE + 5

    return x, y


# ------------------------
# MAIN
# ------------------------

def main():

    canvas = Canvas(
        CANVAS_WIDTH,
        CANVAS_HEIGHT
    )

    # Create maze
    maze = create_empty_maze()

    dfs(maze, 1, 1)

    # Start and Goal
    maze[1][1] = 'S'
    maze[ROWS - 2][COLS - 2] = 'G'

    # Draw maze
    draw_maze(canvas, maze)

    # Draw mouse
    mouse = draw_mouse(canvas)

    # Move mouse to start
    x, y = cell_to_pixel(1, 1)

    canvas.moveto(mouse, x, y)


main()