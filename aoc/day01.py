from .registry import register

def split_into_two_lists(input_str: str) -> tuple[list[int], list[int]]:
    lines = input_str.split('\n')
    left = []
    right = []
    for line in lines: 
        l,r = [ num for num in line.split(' ') if num != '']
        left.append( int(l) )
        right.append( int(r) )
    return left, right

@register(1, 1)
def part1(input_str: str) -> int:
    left, right = split_into_two_lists(input_str)
    left.sort()
    right.sort()
    total = 0
    for l, r in zip(left, right):
        total += abs(l - r)
    return total

@register(1, 2)
def part2(input_str: str) -> int:
    left, right = split_into_two_lists(input_str)
    freqs = {}
    for i in right: 
        if i in freqs: 
            freqs[i] += 1
        else: 
            freqs[i] = 1
    total = 0
    for i in left: 
        total += i * freqs.get(i, 0)
    return total
