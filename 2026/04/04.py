import common
from colorama import Fore, Back, Style

def part_one(data):
    return sum([printer(line) for line in data])

def part_two(data):
    return printer(''.join([line for line in data]))

# How to do - do "split" by X and see which chars are non?
# if there is one char per place? done!
def printer(line):
    i = 0
    while True:
        i += 1
        template = ['?' for _ in range(i)]
        invalid = False
        for pos in range(i):
            for idx in range(pos, len(line), i):
                #print(f'Checking {i} size, {pos}th char: at {idx} in {line} we have {line[idx]} against {template[pos]}')
                if line[idx] != '?' and template[pos] != '?' and line[idx] != template[pos]:
                    invalid = True
                    break
                if line[idx] != '?' and template[pos] == '?':
                    template[pos] = line[idx]
            if invalid:
                break
        if not invalid:
            return i

test_data = {
    "rgbrgbrgbr" : 3,
    "?rv" : 2,
    "o??v???y" : 5,
    "??bg?v??" : 4,
    "??b?????" : 1,
    "???" : 1
}

for line in test_data:
    assert printer(line) == test_data[line]

print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines())}{Style.RESET_ALL}')

assert part_two(common.Loader.load_lines('test')) == 16

print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines())}{Style.RESET_ALL}')