from .registry import register

def split_into_reports(input_str: str) -> list[list[int]]: 
    lines = input_str.split('\n')
    reports = []
    for line in lines: 
        nums = [ int(num) for num in line.split(' ') ]
        reports.append( nums )
    return reports 

def check_monotonic_increasing(report: list[int], least: int, most: int) -> bool:
    if not report:
        return False
    prev = None
    for i in report:
        if prev is None:
            prev = i
        else:
            if (i - prev >= least) and (i - prev <= most):
                prev = i
                continue
            else:
                return False
    return True

def check_monotonic_decreasing(report: list[int], least: int, most: int) -> bool:
    if not report:
        return False
    prev = None
    for i in report:
        if prev is None:
            prev = i
        else:
            if (prev - i >= least) and (prev - i <= most):
                prev = i
                continue
            else:
                return False
    return True

@register(2, 1)
def part1(input_str: str) -> int:
    reports = split_into_reports(input_str)
    num_safe_reports = 0
    for report in reports:
        if check_monotonic_increasing(report, 1, 3):
            num_safe_reports += 1
        elif check_monotonic_decreasing(report, 1, 3):
            num_safe_reports += 1
    return num_safe_reports

@register(2, 2)
def part2(input_str: str) -> int:
    reports = split_into_reports(input_str)
    num_safe_reports = 0
    for report in reports:
        # optimistically try original report
        if check_monotonic_increasing(report, 1, 3):
            num_safe_reports += 1
            continue
        elif check_monotonic_decreasing(report, 1, 3):
            num_safe_reports += 1
            continue
        else: 
            # go over list, try popping each item
            for i in range(len(report)):
                shortened = report[:i] + report[i+1:]
                if check_monotonic_increasing(shortened, 1, 3):
                    num_safe_reports += 1
                    break
                if check_monotonic_decreasing(shortened, 1, 3):
                    num_safe_reports += 1
                    break
    return num_safe_reports
