import pygame
import random

# --- 遊戲設定 ---
pygame.init()
SCREEN_WIDTH = 300
SCREEN_HEIGHT = 600
BLOCK_SIZE = 30
COLUMNS = SCREEN_WIDTH // BLOCK_SIZE
ROWS = SCREEN_HEIGHT // BLOCK_SIZE
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("俄羅斯方塊")

# 顏色
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
COLORS = [
    (0, 255, 255),   # I
    (0, 0, 255),     # J
    (255, 165, 0),   # L
    (255, 255, 0),   # O
    (0, 255, 0),     # S
    (128, 0, 128),   # T
    (255, 0, 0),     # Z
]

# 方塊形狀
SHAPES = [
    [[1, 1, 1, 1]],                  # I
    [[1,0,0],[1,1,1]],               # J
    [[0,0,1],[1,1,1]],               # L
    [[1,1],[1,1]],                   # O
    [[0,1,1],[1,1,0]],               # S
    [[0,1,0],[1,1,1]],               # T
    [[1,1,0],[0,1,1]]                # Z
]

# --- 遊戲邏輯 ---

class Piece:
    def __init__(self, x, y, shape, shape_index):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = COLORS[shape_index]  # 直接用索引決定顏色
        self.rotation = 0

def create_grid(locked_positions={}):
    grid = [[BLACK for _ in range(COLUMNS)] for _ in range(ROWS)]
    for y in range(ROWS):
        for x in range(COLUMNS):
            if (x, y) in locked_positions:
                grid[y][x] = locked_positions[(x, y)]
    return grid

def convert_shape_format(piece):
    positions = []
    shape = piece.shape
    for i, row in enumerate(shape):
        for j, val in enumerate(row):
            if val:
                positions.append((piece.x + j, piece.y + i))
    return positions

def valid_space(piece, grid):
    accepted_positions = [[(x, y) for x in range(COLUMNS) if grid[y][x] == BLACK] for y in range(ROWS)]
    accepted_positions = [x for row in accepted_positions for x in row]
    for pos in convert_shape_format(piece):
        if pos not in accepted_positions:
            if pos[1] >= 0:
                return False
    return True

def check_lost(positions):
    for pos in positions:
        x, y = pos
        if y < 1:
            return True
    return False

def get_shape():
    shape_index = random.randint(0, len(SHAPES) - 1)
    shape = SHAPES[shape_index]
    return Piece(COLUMNS // 2 - len(shape[0]) // 2, 0, shape, shape_index)

def draw_grid(surface, grid):
    for y in range(ROWS):
        for x in range(COLUMNS):
            pygame.draw.rect(surface, grid[y][x], (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
            pygame.draw.rect(surface, GRAY, (x*BLOCK_SIZE, y*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 1)

def clear_rows(grid, locked):
    cleared = 0
    for y in range(ROWS-1, -1, -1):
        row = grid[y]
        if BLACK not in row:
            cleared += 1
            for x in range(COLUMNS):
                try:
                    del locked[(x, y)]
                except:
                    continue
            for key in sorted(locked, key=lambda k: k[1])[::-1]:
                x_old, y_old = key
                color = locked[key]
                if y_old < y:
                    del locked[key]
                    locked[(x_old, y_old + 1)] = color
    return cleared

def draw_window(surface, grid, score=0):
    surface.fill(BLACK)
    draw_grid(surface, grid)
    font = pygame.font.SysFont('comicsans', 30)
    label = font.render(f"Score: {score}", True, (255,255,255))
    surface.blit(label, (10,10))
    pygame.display.update()

def main():
    locked_positions = {}
    grid = create_grid(locked_positions)

    change_piece = False
    run = True
    current_piece = get_shape()
    next_piece = get_shape()
    clock = pygame.time.Clock()
    fall_time = 0
    fall_speed = 0.5
    score = 0

    while run:
        grid = create_grid(locked_positions)
        fall_time += clock.get_rawtime()
        clock.tick()

        if fall_time/1000 >= fall_speed:
            fall_time = 0
            current_piece.y += 1
            if not valid_space(current_piece, grid) and current_piece.y > 0:
                current_piece.y -= 1
                change_piece = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current_piece.x -= 1
                    if not valid_space(current_piece, grid):
                        current_piece.x += 1
                elif event.key == pygame.K_RIGHT:
                    current_piece.x += 1
                    if not valid_space(current_piece, grid):
                        current_piece.x -= 1
                elif event.key == pygame.K_DOWN:
                    current_piece.y += 1
                    if not valid_space(current_piece, grid):
                        current_piece.y -= 1
                elif event.key == pygame.K_UP:
                    # 旋轉方塊
                    current_piece.shape = [list(row) for row in zip(*current_piece.shape[::-1])]
                    if not valid_space(current_piece, grid):
                        # 旋轉回原本
                        current_piece.shape = [list(row) for row in zip(*current_piece.shape)][::-1]

        piece_positions = convert_shape_format(current_piece)
        for pos in piece_positions:
            x, y = pos
            if y >= 0:
                grid[y][x] = current_piece.color

        if change_piece:
            for pos in piece_positions:
                locked_positions[pos] = current_piece.color
            current_piece = next_piece
            next_piece = get_shape()
            change_piece = False
            score += clear_rows(grid, locked_positions) * 10

        draw_window(SCREEN, grid, score)

        if check_lost(locked_positions):
            run = False

    pygame.display.quit()

if __name__ == "__main__":
    main()
