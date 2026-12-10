import math
from typing import Any

import common
from colorama import Fore, Back, Style

def get_if_exists(map, x, y):
    if 0 <= x < len(map) and 0 <= y < len(map[0]):
        return map[x][y]
    return None

def find_min_candidate(light_map, candidates):
    mc = 9999
    mci = 0
    for c in candidates:
        if len(light_map[c]) < mc:
            mci = c
            mc = len(light_map[c])
    return mci

class LigthMap:
    def __init__(self, connections):
        # Build light map first (all connections, both directions)
        light_map = {}
        for connection_entry in connections:
            orig = int(connection_entry.split('-')[0])
            for t in connection_entry.split('-')[1].split(','):
                tgt = int(t)
                if orig not in light_map:
                    light_map[orig] = set()
                if tgt not in light_map:
                    light_map[tgt] = set()
                light_map[orig].add(tgt)
                light_map[tgt].add(orig)

        assert int(math.sqrt(len(light_map))) == math.sqrt(len(light_map))

        self._size = int(math.sqrt(len(light_map)))
        self._light_map = [[0 for _ in range(self._size)] for _ in range(self._size) ]
        self._coords = {}
        self._rotation = 0
        # Map is done, eating starts - find corners
        for item in light_map:
            if len(light_map[item]) == 2:
                self._light_map[0][0] = item
                break

        # one corner only (untangle from there)
        for cx in range(self._size):
            for cy in range(self._size):
                if cx == 0 and cy == 0:
                    continue # stupid skip, I would prefer generic cond but whatevaaaaaa
                # find neighbours - up and left; there should be exactly ONE
                candidates = None
                if cx > 0:
                    candidates = [_ for _ in light_map[self._light_map[cx-1][cy]]]  # clone!
                    self.trim_candidate(candidates, cx-1, cy-1)
                    self.trim_candidate(candidates, cx-1, cy+1)
                    self.trim_candidate(candidates, cx-2, cy)
                if cy > 0:
                    candidates = [_ for _ in light_map[self._light_map[cx][cy-1]] if candidates is None or _ in candidates]
                    self.trim_candidate(candidates, cx-1, cy-1)
                    self.trim_candidate(candidates, cx, cy-2)
                self._light_map[cx][cy] = find_min_candidate(light_map, candidates)

        self.compute_coords()
        self._delta = (0,0)

    def anchor(self, anchors):
        # easy - just check first anchor, get DELTA and check if others have matching deltas - if not, rotate 8 times and fail
        while True:
            diffs = set([(self._coords[a][0] - coords[0], self._coords[a][1] - coords[1])  for a, coords in anchors.items()])
            if len(diffs) == 1:
                self._delta = diffs.pop()
                return
            else:
                self.rotate()

    def rotate(self):
        self._rotation += 1
        if self._rotation == 4:
            self._light_map = common.transpose_matrix(self._light_map)
        elif self._rotation == 8:
            raise 'ERROR'
        else:
            self._light_map = common.rotate_matrix_cw(self._light_map)
        self.compute_coords()

    def compute_coords(self):
        self._coords = {}
        for cx in range(self._size):
            for cy in range(self._size):
                self._coords[self._light_map[cx][cy]] = (cx,cy)

    def get_coords(self, item):
        return self._coords[item][0] - self._delta[0], self._coords[item][1] - self._delta[1]

    def trim_candidate(self, candidates: list[Any], cx: int, cy: int):
        if get_if_exists(self._light_map, cx, cy) and get_if_exists(self._light_map, cx, cy) in candidates:
            candidates.remove(get_if_exists(self._light_map, cx, cy))

    def get_center(self):
        center = self._size // 2
        return self._light_map[center][center]

    def __str__(self):
        divider = '   '.join(['|' for _ in range(self._size)]) + "\n"
        divider.join(['--'.join([_ for _ in line]) for line in self._light_map])


def part_one(connections):
    lm = LigthMap(connections)
    return lm.get_center()

def part_two(data, anchors=None, light=2026):
    if anchors is None:
        anchors = {1: [47, 30], 2: [29, 59], 3: [56, 35]}
    lm = LigthMap(data)
    lm.anchor(anchors)
    return lm.get_coords(light)

assert part_one(common.Loader.load_lines('test')) == 6
assert part_one(common.Loader.load_lines('test2')) == 25
print(f'Part 1: {Fore.BLACK}{Back.GREEN}{part_one(common.Loader.load_lines())}{Style.RESET_ALL}')

assert part_two(common.Loader.load_lines('test'), {1: [11,20], 2:[10,22], 3:[12,20]}, 7) == (12,22)
print(f'Part 2: {Fore.BLACK}{Back.GREEN}{part_two(common.Loader.load_lines())}{Style.RESET_ALL}')