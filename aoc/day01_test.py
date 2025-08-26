from .day01 import part1, part2

input_str = """3   4
4   3
2   5
1   3
3   9
3   3"""

def test_part1_with_sample_input():
    result = part1(input_str)
    assert result == 11 

def test_part2_with_sample_input():
    result = part2(input_str)
    assert result == 31