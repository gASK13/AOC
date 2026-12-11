import common
from colorama import Fore, Back, Style

# X is at 123,456 means that location X is at coordinates 123,456.
# Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
# Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)

class LocationInstruction:
    def __init__(self, line):
        self.x = None
        self.y = None
        self._deltas = {}
        self._dependencies = []
        self.key = line.split(' is ')[0]
        self.parse(line)

    def parse(self, line):
        part = line.split(' is ')[1]
        if part.startswith('at '):
            assert self.x is None
            assert self.y is None
            self.x = int(part[2:].split(',')[0])
            self.y = int(part[2:].split(',')[1])
        if ' from ' in part:
            dx = int(part.split(' from ')[0].split(',')[0])
            dy = int(part.split(' from ')[0].split(',')[1])
            dd = part.split(' from ')[1]
            self._deltas[dd] = (dx,dy)
        if part.startswith('between '):
            self._dependencies.append((part.split('between ')[1].split(' and '), []))

    def __repr__(self):
        return f'LocationInstruction {self.key} => {self.x}, {self.y}'

    def __str__(self):
        return self.__repr__()

    def is_done(self):
        return self.x is not None and self.y is not None

    def is_move(self):
        return len(self._deltas) > 0

    def get_opposite_line(self):
        for d in self._deltas:
            return f'{d} is {-(self._deltas[d][0])},{-(self._deltas[d][1])} from {self.key}'
        return None

    def process_dependency(self, dependency):
        if dependency.key in self._deltas:
            dx, dy = self._deltas[dependency.key]
            self.x = dependency.x + dx
            self.y = dependency.y + dy
            del self._deltas[dependency.key]
        for (deps, seen) in self._dependencies:
            if dependency.key in deps:
                if len(seen) == 1:
                    assert int((dependency.x + seen[0].x) / 2) == (dependency.x + seen[0].x) / 2
                    assert int((dependency.y + seen[0].y) / 2) == (dependency.y + seen[0].y) / 2
                    self.x = int((dependency.x + seen[0].x) / 2)
                    self.y = int((dependency.y + seen[0].y) / 2)
                elif len(seen) == 0:
                    seen.append(dependency)
                    deps.remove(dependency.key)

def part_one(data):
    return find_coords(data)

def part_two(data):
    return find_coords(data, "X")

def process_location(locations, line):
    li = LocationInstruction(line)
    if li.key in locations:
        locations[li.key].parse(line)
    else:
        locations[li.key] = li
    return li

def find_coords(data, item='SHOVEL'):
    locations = {}
    for line in data:
        li = process_location(locations, line)
        if li.is_move():
            process_location(locations, li.get_opposite_line())

    processed = {}
    while len(locations) > 1 and item not in processed:
        to_remove = []
        for li in locations:
            if locations[li].is_done():
                processed[li] = locations[li]
                for lii in locations:
                    locations[lii].process_dependency(locations[li])
                to_remove.append(li)
        if len(to_remove) == 0:
            raise RuntimeError("GOT STUCK!")
        for li in to_remove:
            del locations[li]

    return processed[item].x, processed[item].y



assert part_one(common.Loader.load_lines('test2')) == (10185,13797)
assert part_one(common.Loader.load_lines('test')) == (10185,13797)

print('TEST DONE!')

print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines())}{Style.RESET_ALL}')

print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines())}{Style.RESET_ALL}')