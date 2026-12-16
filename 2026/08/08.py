import common
from colorama import Fore, Back, Style

def part_one(data):
    return get_password_using_the_power_of_math(data)

def part_two(data):
    return get_password_using_the_power_of_math(data, 100000000000000)

def get_password(data, offset=0):
    seed = data[0][6:]
    start = int(data[1][16:]) + offset
    length = int(data[2][17:])

    pwd = seed
    step = 0
    while len(pwd) < length+start:
        pwd += ''.join(reversed(pwd[step:step+(step+1)]))
        step += 1
        print(f'Step {step} @ {len(pwd)}')
    return pwd[start-1:(start-1+length)]

def get_password_using_the_power_of_math(data, offset=0):
    seed = data[0][6:]
    start = int(data[1][16:]) + offset
    length = int(data[2][17:])

    # ALL OF THIS IS IN 1-based counts!
    steps = [len(seed)]
    curr_len = len(seed)
    step = 1
    while curr_len < length + start:
        curr_len += step
        step += 1
        steps.append(curr_len)

    # now for EACH char do the math (we can land in between)
    pwd = ''
    for idx in range(start, start + length):
        # find step and go BACK in time :D
        wi = idx
        while wi > steps[0]:
            i = 1
            while i < len(steps):
                if steps[i - 1] < wi <= steps[i]:
                    break
                i += 1
            wi = 2*i - wi + steps[i-1]
        pwd += seed[wi - 1]  # convert to 0-based!

    return pwd


assert part_one(common.Loader.load_lines('test')) == 'dceacbed'
print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines())}{Style.RESET_ALL}')

assert part_two(common.Loader.load_lines('test')) == 'edebcaac'
print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines())}{Style.RESET_ALL}')