from .registry import register

DIRS = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

def count_word(grid: list[str], word: str) -> int:
    row_length = len(grid)
    col_length = len(grid[0])
    word_length = len(word)

    def in_bounds(r: int, c: int) -> bool:
        return 0 <= r < row_length and 0 <= c < col_length

    total = 0
    for row in range(row_length):
        for col in range(col_length):
            if grid[row][col] != word[0]:
                continue

            for dr, dc in DIRS:
                # Quick reject: the *end* cell must also be inside the grid.
                end_r = row + (word_length - 1) * dr
                end_c = col + (word_length - 1) * dc
                if not in_bounds(end_r, end_c):
                    continue

                if all(grid[row + k * dr][col + k * dc] == word[k] for k in range(word_length)):
                    total += 1
    return total

def parse_into_grid(input_str: str) -> list[str]:
    lines = [ line.strip() for line in input_str.splitlines() ]
    assert len(lines[0]) != 0, "Empty input string"
    length = len(lines[0])
    assert all(len(row) == length for row in lines), "Ragged grid"
    return lines

@register(4, 1)
def part1(input_str: str) -> int:
    grid = parse_into_grid(input_str)
    return count_word(grid, 'XMAS') 

def count_x_mas(grid: list[str]) -> int:
    row_length = len(grid)
    col_length = len(grid[0])
    valid = {('M', 'A', 'S'), ('S', 'A', 'M')}

    total = 0 
    for row in range(1, row_length - 1):
        for col in range(1, col_length - 1):
            if grid[row][col] != 'A':
                continue 

            diag1 = (grid[row-1][col-1], grid[row][col], grid[row+1][col+1])  # NW -> SE
            diag2 = (grid[row-1][col+1], grid[row][col], grid[row+1][col-1])  # NE -> SW

            if diag1 in valid and diag2 in valid:
                total += 1

    return total 

@register(4, 2)
def part2(input_str: str) -> int:
    grid = parse_into_grid(input_str)
    return count_x_mas(grid)