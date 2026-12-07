import common
from colorama import Fore, Back, Style

def replace(num, src, tgt):
    if src == 0 and num == 0:
        return tgt
    return int(str(num).replace(str(src), str(tgt)))

def oct(num):
    retval = 0
    factor = 1
    wn = num
    while wn > 0:
        retval += factor * (wn % 8)
        wn //= 8
        factor *= 10
    return retval

assert oct(123) == 173
assert oct(173) == 255

def parse_buttons(buttons):
    functions = []
    for button in buttons:
        if button == '[oct]':
            functions.append(oct)
        elif button == '[bksp]':
            functions.append(lambda n: n // 10)
        elif button.startswith('[*'):
            val = int(button[2:-1])
            functions.append(lambda n, v=val : v * n)
        elif button.startswith('[/'):
            val = int(button[2:-1])
            functions.append(lambda n,v=val : n // v)
        elif button.startswith('[') and '->' in button:
            vals = [int(_) for _ in button[1:-1].split('->')]
            functions.append(lambda n,s=vals[0],t=vals[1] : replace(n, s, t))
        elif button.startswith('['):
            val = int(button[1:-1])
            functions.append(lambda n,v=val : n * 10 + v)

    return functions

def press_buttons(data, max=None):
    button_functions = parse_buttons(data.split(' '))
    values = {0}
    iter = 1
    while True:
        new_values = set()
        for value in values:
            for bfc in button_functions:
                new_val = bfc(value)
                if new_val < 10000:
                    new_values.add(bfc(value))
                else:
                    new_values.add(value)
        if values == new_values:
            break
        values = new_values
        iter += 1
        if max is not None and iter > max:
            break

    return sum(values)

def part_one(data):
    return press_buttons(data, 3)

def part_two(data):
    return press_buttons(data)

assert part_one('[9] [*9] [/2] [1->9] [oct] [bksp]') == 4268
print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines()[0])}{Style.RESET_ALL}')


assert part_two('[9] [*9] [/2] [1->9] [oct] [bksp]') == 35332647
print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines()[0])}{Style.RESET_ALL}')