from .registry import register

# Top left of grid is (0,0)
DIRS = [(-1,0), (0,1), (1,0), (0,-1)] # is this even necessary? 
POS_MAP = { '^': DIRS[0], '>': DIRS[1], 'v': DIRS[2], '<': DIRS[3] }

def find_guard(grid: list[str]) -> tuple[int, int]:
    guard_chars = POS_MAP.keys()
    for r, row in enumerate(grid): 
        for c, col in enumerate(row): 
            if col in guard_chars:
                return r, c
    raise Exception('Did not find guard in grid')

def in_bounds(grid: list[str], row: int, col: int) -> bool:
    num_rows = len(grid)
    if row >= num_rows or row < 0:
        return False
    num_cols = len(grid[0])
    if col >= num_cols or col < 0: 
        return False
    return True

def replace_char(grid: list[str], row: int, col: int, new_char: str) -> None: 
    row_str = grid[row]
    new_row = row_str[:col] + new_char + row_str[col+1:]
    grid[row] = new_row

def turn_guard(grid: list[str], row: int, col: int) -> None: 
    guard_char = grid[row][col]
    positions = list(POS_MAP.keys())
    for i, p in enumerate(positions): 
        if guard_char == p:
            new_guard_char = positions[(i + 1) % len(positions)]
            replace_char(grid, row, col, new_guard_char)
            return 
    raise Exception('Invalid guard turn logic')

def guard_takes_step(grid: list[str], row: int, col: int) -> tuple[int, int]:
    took_step = False 
    while not took_step:
        guard_char = grid[row][col]
        delta_row, delta_col = POS_MAP[guard_char]
        new_row = row + delta_row
        new_col = col + delta_col
        if not in_bounds(grid, new_row, new_col):
            break
        elif grid[new_row][new_col] == '#': 
            turn_guard(grid, row, col)
        else: 
            replace_char(grid, new_row, new_col, guard_char)
            replace_char(grid, row, col, '.')
            took_step = True 
    return new_row, new_col

def traverse_grid(grid: list[str], guard_row: int, guard_col: int) -> int:
    seen = set()
    row = guard_row
    col = guard_col
    while in_bounds(grid, row, col): 
        seen.add((row, col))
        row, col = guard_takes_step(grid, row, col)
    return len(seen)

def parse_grid(input_str: str) -> list[str]:
    return input_str.strip().split('\n')

@register(6, 1)
def part1(input_str: str) -> int:
    grid = parse_grid(input_str)
    guard_row, guard_col = find_guard(grid)
    num_positions = traverse_grid(grid, guard_row, guard_col)
    return num_positions

# @register(6, 2)
# def part2(input_str: str) -> int:
#     pass
    