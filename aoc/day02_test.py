from .day02 import part1, part2

input_str = """7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9"""

def test_part1_with_sample_input():
    result = part1(input_str)
    assert result == 2 

def test_part2_with_sample_input():
    result = part2(input_str)
    assert result == 4

# greedy algo doesn't work; keeps 32 instead of 30
def test_part2_anti_greedy_case():
    instr = """29 32 30 31 34 35 37
54 56 54 57 54"""
    result = part2(instr)
    assert result == 1

if __name__ == "__main__": # for debugging, run this script independently
    test_part1_with_sample_input()
    test_part2_with_sample_input()
    test_part2_anti_greedy_case()