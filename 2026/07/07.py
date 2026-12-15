import common
from colorama import Fore, Back, Style
from enum import Enum
import numpy as np

# X is at 123,456 means that location X is at coordinates 123,456.
# Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
# Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)

class RuleType(Enum):
    ADD = 1
    BETWEEN = 2
    NEXT_STEP = 3

# rethink this
# X is at? Easy, just "at"
# X is from? connect the two and set it "backwards"
# X is between Y and Z?
# - now this is tricky! it can be X = (Y+Z)/2 or Y = X - (Z-X) or Z = X - (Y-X)
class Rule:
    # For "NEXT_STEP" the OX is "original" (between) node
    def __init__(self, target, sources, type):
        self.target = target
        self.type = type
        assert len(sources) == 2
        self.sources = sources

    def get_equation(self, idxs):
        a = [0 for _ in range(len(idxs))]
        if self.type == RuleType.BETWEEN:
            a[idxs.index(self.target.key)] = 2
            a[idxs.index(self.sources[0].key)] = -1
            a[idxs.index(self.sources[1].key)] = -1
            return a, 0, 0
        elif self.type == RuleType.ADD:
            a[idxs.index(self.target.key)] = 1
            a[idxs.index(self.sources[0].key)] = -1
            return a, self.sources[1].x, self.sources[1].y
        return None

    def compute_coords(self):
        if self.sources[0].get_coords() is None or self.sources[1].get_coords() is None:
            return None
        px, py = self.sources[0].get_coords()
        ox, oy = self.sources[1].get_coords()
        if self.type == RuleType.ADD:
            return px+ox, py+oy
        elif self.type == RuleType.BETWEEN:
            assert int((px+ox)/2) == (px+ox)/2
            assert int((py+oy)/2) == (py+oy)/2
            return int((px+ox)/2), int((py+oy)/2)
        elif self.type == RuleType.NEXT_STEP:
            return ox - (px - ox), oy - (py - oy)
        return None

    def postprocess(self):
        if self.type == RuleType.BETWEEN:
            for rule in self.sources[0].rules:
                if rule.type == RuleType.ADD and rule.sources[0] == self.target:
                    print(f'Added rule between {self.sources[1]} and {self.target}')
                    self.sources[1].rules.append(Rule(self.sources[1], [self.target, build_dummy_location(-rule.sources[1].x, -rule.sources[1].y)], RuleType.ADD))
                    self.target.rules.append(Rule(self.target, [self.sources[1], build_dummy_location(rule.sources[1].x, rule.sources[1].y)], RuleType.ADD))
                if rule.type == RuleType.ADD and rule.sources[0] == self.sources[1]:
                    assert int(rule.sources[1].x / 2) == rule.sources[1].x / 2
                    assert int(rule.sources[1].y / 2) == rule.sources[1].y / 2
                    print(f'Added rule between {self.sources[1]} and {self.target} and {self.sources[0]}')
                    self.target.rules.append(Rule(self.target, [self.sources[1], build_dummy_location(int(rule.sources[1].x / 2), int(rule.sources[1].y / 2))], RuleType.ADD))
                    self.sources[1].rules.append(Rule(self.sources[1], [self.target, build_dummy_location(-int(rule.sources[1].x / 2), -int(rule.sources[1].y / 2))], RuleType.ADD))
                    self.sources[0].rules.append(Rule(self.sources[0], [self.target, build_dummy_location(int(rule.sources[1].x / 2), int(rule.sources[1].y / 2))], RuleType.ADD))
                    self.target.rules.append(Rule(self.target, [self.sources[0], build_dummy_location( -int(rule.sources[1].x / 2), -int(rule.sources[1].y / 2))], RuleType.ADD))
            for rule in self.sources[1].rules:
                if rule.type == RuleType.ADD and rule.sources[0] == self.target:
                    print(f'Added rule between {self.sources[0]} and {self.target}')
                    self.sources[0].rules.append(Rule(self.sources[0], [self.target, build_dummy_location(-rule.sources[1].x, -rule.sources[1].y)], RuleType.ADD))
                    self.target.rules.append(Rule(self.target, [self.sources[0], build_dummy_location(rule.sources[1].x, rule.sources[1].y)], RuleType.ADD))

    def __repr__(self):
        return f'{self.type} >> {self.sources}'

    def __str__(self):
        return self.__repr__()

class Location:
    def __init__(self, key=None):
        self.x = None
        self.y = None
        self.key = key
        self.rules = []

    def get_coords(self):
        if self.x and self.y:
            return self.x, self.y
        return None

    def compute_coords(self):
        if self.x is None and self.y is None:
            for rule in self.rules:
                if rule.compute_coords() is not None:
                    self.x, self.y = rule.compute_coords()
                    return True
        return False

    def __str__(self):
        return f'{self.key} @ ({self.x}, {self.y})'

    def __repr__(self):
        return self.__str__()

    def __hash__(self) -> int:
        return hash(self.key) if self.key else self.x * 10000 + self.y

    def __eq__(self, value: object, /) -> bool:
        if value.key is None and self.key is None:
            if value.x == self.x and value.y == self.y:
                return True
        elif value.key == self.key:
            return True
        return False



def part_one(data):
    return find_coords(data)

def part_two(data):
    return find_coords(data, "X")

def build_dummy_location(x, y):
    l = Location()
    l.x = x
    l.y = y
    return l

def process_locations(data, keep, optimize=True):
    locations = {}
    rules = []

    for line in data:
        key, instruction = line.split(' is ')
        if key not in locations:
            locations[key] = Location(key)
        if instruction.startswith('at '):
            nx = int(instruction[2:].split(',')[0])
            ny = int(instruction[2:].split(',')[1])
            locations[key].x = nx
            locations[key].y = ny
        if ' from ' in instruction:
            dx = int(instruction.split(' from ')[0].split(',')[0])
            dy = int(instruction.split(' from ')[0].split(',')[1])
            dd = instruction.split(' from ')[1]
            if dd not in locations:
                locations[dd] = Location(dd)
            locations[key].rules.append(Rule(locations[key], [locations[dd], build_dummy_location(dx, dy)], RuleType.ADD))
            if optimize:
                locations[dd].rules.append(Rule(locations[dd], [locations[key], build_dummy_location(-dx, -dy)], RuleType.ADD))
        if instruction.startswith('between '):
            ft, st = instruction.split('between ')[1].split(' and ')
            if ft not in locations:
                locations[ft] = Location(ft)
            if st not in locations:
                locations[st] = Location(st)
            r = Rule(locations[key], [locations[ft], locations[st]], RuleType.BETWEEN)
            rules.append(r)
            locations[key].rules.append(r)
            if optimize:
                locations[ft].rules.append(Rule(locations[ft], [locations[key], locations[st]], RuleType.NEXT_STEP))
                locations[st].rules.append(Rule(locations[st], [locations[key], locations[ft]], RuleType.NEXT_STEP))

    if not optimize:
        return locations

    for rule in rules:
        rule.postprocess()

    rules = []
    for loc in locations:
        rules += locations[loc].rules

    for i in range(len(rules)):
        for j in range(i + 1, len(rules)):
            if rules[i].type == rules[j].type and rules[i].sources[0] == rules[j].sources[0] and rules[i].sources[1] == rules[j].sources[1] and rules[i].target != rules[j].target:
                # Take one of those, merge rules and REPLACE it
                perm = rules[i].target
                remove = rules[j].target
                for rule in rules:
                    if rule.target == remove:
                        rule.target = perm
                    if rule.sources[0] == remove:
                        rule.sources[0] = perm
                    if rule.sources[1] == remove:
                        rule.sources[1] = perm
                perm.rules += remove.rules
                if remove.key == keep:
                    del locations[perm.key]
                    perm.key = remove.key
                    locations[remove.key] = perm
                else:
                    del locations[remove.key]

    return locations

def solve_equations(data, item='SHOVEL'):
    locations = process_locations(data, item, False)
    lkeys = [k for k in locations.keys()]
    A = []
    Bx = []
    By = []
    for loc in locations:
        if locations[loc].get_coords():
            A.append([1 if lkeys[i] == locations[loc].key else 0 for i in range(len(lkeys)) ])
            Bx.append(locations[loc].get_coords()[0])
            By.append(locations[loc].get_coords()[1])
        for rule in locations[loc].rules:
            if rule.get_equation(lkeys):
                a, bx, by = rule.get_equation(lkeys)
                A.append(a)
                Bx.append(bx)
                By.append(by)

    A = np.array(A)
    Bx = np.array(Bx)
    By = np.array(By)
    B = np.column_stack([Bx, By])
    vect = np.linalg.lstsq(A, B)[0]
    print(vect[lkeys.index(item)])
    return [round(v) for v in vect[lkeys.index(item)]]


def find_coords(data, item='SHOVEL'):
    locations = process_locations(data, item)
    goal = locations[item]
    # DFS
    buffer = [goal]
    broken = set()
    while goal.get_coords() is None and len(buffer) > 0:
        next = buffer.pop()
        next.compute_coords()
        if next.get_coords() is None:
            # Put in all rules AND next
            if next not in broken:
                broken.add(next)
                if len(next.rules) > 0:
                    for rule in next.rules:
                        buffer.append(next)
                        for src in rule.sources:
                            if src.key is not None:
                                buffer.append(src)
                else:
                    print(f'{next.key} is a DEAD END!')

    return goal.get_coords()

assert part_one(common.Loader.load_lines('test2')) == (10185,13797)
assert part_one(common.Loader.load_lines('test')) == (10185,13797)

assert solve_equations(common.Loader.load_lines('test')) == [10185,13797]
assert solve_equations(common.Loader.load_lines('test2')) == [10185,13797]

print('TEST DONE!')

print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines())}{Style.RESET_ALL}')
print(f'Part 1 (LA WAY): {Fore.BLACK}{Back.GREEN}{solve_equations(common.Loader.load_lines())}{Style.RESET_ALL}')

print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines())}{Style.RESET_ALL}')
print(f'Part 2 (LA WAY): {Fore.BLACK}{Back.GREEN}{solve_equations(common.Loader.load_lines(), "X")}{Style.RESET_ALL}')