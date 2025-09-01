from .registry import register
import re 

@register(3, 1)
def part1(input_str: str) -> int:
    mul_regex = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)')
    matches = mul_regex.findall(input_str)
    total = 0
    for match in matches:
        l, r = match
        total += int(l) * int(r) 
    return total

@register(3, 2)
def part2(input_str: str) -> int:
    token_regex = re.compile(r"(?P<mul>mul\((?P<l>\d{1,3}),(?P<r>\d{1,3})\))|(?P<do>do\(\))|(?P<dont>don\'t\(\))") 
    enabled = True 
    total = 0
    for match in token_regex.finditer(input_str):
        print(f"match: {match}")
        if match.group('do'):
            print('do')
            enabled = True 
        elif match.group('dont'):
            print('dont')
            enabled = False 
        elif match.group('mul'):
            print('mul')
            if enabled:
                print(f"l: {match.group('l')}, r: {match.group('r')}")
                total += int(match.group('l')) * int(match.group('r'))
    return total 