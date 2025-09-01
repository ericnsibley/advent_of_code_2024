from .registry import register
from typing import TypeAlias 

Rules_Map: TypeAlias = dict[int, list[int]]
def parse_into_rules(s: str) -> Rules_Map:
    rules = s.split('\n')
    di = {}
    for rule in rules:
        raw = rule.split('|')
        assert len(raw) == 2
        l = int(raw[0])
        r = int(raw[1])
        if l in di: 
            di[l].append( r )
        else: 
            di[l] = [ r ]
    return di 

Updates_List: TypeAlias = list[list[int]]
def parse_into_updates(s: str) -> Updates_List:
    raw_lines = s.split('\n')
    lines = []
    for line in raw_lines: 
        nums = line.split(',')
        lines.append( [ int(num) for num in nums ] ) 
    return lines 

def parse(s: str) -> tuple[Rules_Map, Updates_List]: 
    raw = s.split('\n\n')
    assert len(raw) == 2
    raw_rules, raw_updates = raw
    rules = parse_into_rules(raw_rules)
    updates = parse_into_updates(raw_updates)
    return rules, updates

def valid(rules_list: list[int], seen: list[int]) -> bool:
    for rule in rules_list:
        if rule in seen:
            return False
    return True

def sum_middle_nums(updates: Updates_List) -> int: 
    total = 0
    for update in updates: 
        assert len(update) % 2 == 1 # checking assumption that updates always have an odd length
        middle = len(update) // 2
        total += update[middle]
    return total

def filter_updates_into_correct_incorrect(rules: Rules_Map, updates: Updates_List) -> tuple[Updates_List, Updates_List]:
    correct_updates: Updates_List = []
    incorrect_updates: Updates_List = []
    for update in updates:
        seen = []
        page_is_valid = True
        for page in update:
            rules_for_page = rules.get(page, [])
            if not valid(rules_for_page, seen):
                page_is_valid = False
                incorrect_updates.append( update )
                break 
            else:
                seen.append( page )
        if page_is_valid:
            correct_updates.append( update )
    return correct_updates, incorrect_updates

@register(5, 1)
def part1(input_str: str) -> int:
    rules, updates = parse(input_str)
    correct_updates, _ = filter_updates_into_correct_incorrect(rules, updates)
    return sum_middle_nums(correct_updates)

def bubble_sort_incorrect_updates(rules: Rules_Map, updates: Updates_List) -> Updates_List: 
    sorted_updates = []
    for update in updates: 
        current_update = []
        for page in update: 
            rules_for_page = rules.get(page, [])
            current_update.append( page )
            position = len(current_update) - 1
            while position > 0 and not valid(rules_for_page, current_update[:position]):
                current_update[position - 1], current_update[position] = current_update[position], current_update[position - 1]
                position -= 1
        sorted_updates.append(current_update)
    return sorted_updates

@register(5, 2)
def part2(input_str: str) -> int:
    rules, updates = parse(input_str)
    _, incorrect_updates = filter_updates_into_correct_incorrect(rules, updates)
    sorted_updates = bubble_sort_incorrect_updates(rules, incorrect_updates)
    return sum_middle_nums(sorted_updates)
    