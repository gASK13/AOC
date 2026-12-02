import common
from colorama import Fore, Back, Style

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
def part_one(program):
    order = "roygbv"
    current = 0
    length = 0
    for p in program:
        while True:
            length += 1
            current += 1
            current %= len(order)
            if order[current] == p:
                break
    return length

def part_two(program):
    new_order = [c for c in "rvbgyo"]
    length = 0
    program = [c for c in program]
    addition = 6
    while len(program) > 0:
        while new_order[0] not in program:
            new_order.pop(0)
            addition -= 1
        while new_order[0] in program:
            i = program.index(new_order[0])
            program.pop(i)
            length += addition
            addition = 6

    return length

assert part_one("obbvb") == 16
assert part_one("roygbv") == 11
assert part_one("vbgyor") == 30
assert part_one("vvvvvv") == 35
print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines()[0])}{Style.RESET_ALL}')

assert part_two("rybryb") == 32
assert part_two("vrvbvg") == 33
assert part_two("groovyyoyo") == 55
assert part_two("roygbvroygbvroygbv") == 103
print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines()[0])}{Style.RESET_ALL}')
