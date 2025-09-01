from .day04 import part1, part2

input_str = """MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX"""

def test_part1_with_sample_input():
    result = part1(input_str)
    assert result == 18

def test_part2_with_sample_input():
    result = part2(input_str)
    assert result == 9 