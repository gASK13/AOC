import common
from colorama import Fore, Back, Style

def part_one(numbers):
    return get_three_x_common_product(numbers)

def part_two(numbers):
    return get_three_x_common_product(numbers, most = False)

def get_three_x_common_product(numbers, most = True):
    counts = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1

    result = [(item, count) for item, count in counts.items()]
    result.sort(key=lambda x: x[1], reverse=most)
    return result[0][0] * result[1][0] * result[2][0]

assert part_one(common.Loader.load_lines('test', True)) == 186276
print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines(numeric=True))}{Style.RESET_ALL}')

assert part_two(common.Loader.load_lines('test', True)) == 193050
print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines(numeric=True))}{Style.RESET_ALL}')