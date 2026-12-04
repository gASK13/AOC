import common
from colorama import Fore, Back, Style
import os

def is_tree(map, x, y):
    return 0 <= y < len(map) and 0 <= x < len(map[y]) and map[y][x] == '#'

def part_one(map):
    return compute(map)

def part_two(map):
    return compute(map, True)

def compute(map, skew=False):
    count = 0
    for sy in range(len(map)):
        for sx in range(len(map[0])):
            for sy2 in range(sy, len(map) if skew else sy+1):
                for sx2 in range(sx+1, len(map[0])):
                    dx = sx2 - sx
                    dy = sy2 - sy
                    if is_tree(map, sx, sy) and is_tree(map, sx2, sy2) and is_tree(map, sx2-dy, sy2+dx) and is_tree(map, sx-dy, sy+dx):
                        count += 1
    return count

for file in os.listdir("tests"):
    num = int(file.split('_')[1])
    print(file)
    assert part_one(common.Loader.load_matrix('./tests/' + file)) == num

print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_matrix())}{Style.RESET_ALL}')

for file in os.listdir("tests_p2"):
    num = int(file.split('_')[1])
    assert part_two(common.Loader.load_matrix('./tests_p2/' + file)) == num

print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_matrix())}{Style.RESET_ALL}')