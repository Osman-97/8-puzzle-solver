import heapq
import random
import time

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def count_inversions(state: tuple) -> int:
    nums = [n for n in state if n != 0]
    inv = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] > nums[j]:
                inv += 1
    return inv


def is_solvable(state: tuple) -> bool:
    return count_inversions(state) % 2 == 0


def h1_misplaced_tiles(state: tuple) -> int:
    return sum(1 for i, val in enumerate(state) if val != 0 and val != GOAL_STATE[i])


def h2_manhattan(state: tuple) -> int:
    dist = 0
    for idx, val in enumerate(state):
        if val != 0:
            goal_idx = val - 1
            dist += abs(idx // 3 - goal_idx // 3) + abs(idx % 3 - goal_idx % 3)
    return dist


def get_neighbors(state: tuple) -> list[tuple]:
    neighbors = []
    blank = state.index(0)
    r, c = blank // 3, blank % 3
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            target = nr * 3 + nc
            lst = list(state)
            lst[blank], lst[target] = lst[target], lst[blank]
            neighbors.append(tuple(lst))
    return neighbors


def is_adjacent(idx1: int, idx2: int) -> bool:
    return abs(idx1 // 3 - idx2 // 3) + abs(idx1 % 3 - idx2 % 3) == 1


def swap_tiles(state: tuple, idx: int) -> tuple:
    blank = state.index(0)
    if is_adjacent(idx, blank):
        lst = list(state)
        lst[blank], lst[idx] = lst[idx], lst[blank]
        return tuple(lst)
    return state


def generate_random_solvable() -> tuple:
    while True:
        state = list(GOAL_STATE)
        random.shuffle(state)
        t = tuple(state)
        if is_solvable(t) and t != GOAL_STATE:
            return t


def shuffle_valid_moves(state: tuple, steps: int = 20) -> tuple:
    curr, prev = state, None
    for _ in range(steps):
        options = [n for n in get_neighbors(curr) if n != prev]
        prev = curr
        curr = random.choice(options)
    return curr


def a_star_search(start_state: tuple, heuristic: str = "H2"):
    h_fn = h2_manhattan if heuristic == "H2" else h1_misplaced_tiles
    t0 = time.perf_counter()

    if start_state == GOAL_STATE:
        return [start_state], 0, 0.0

    pq = [(h_fn(start_state), 0, start_state, [start_state])]
    visited = {start_state: 0}
    expanded = 0

    while pq:
        f, g, curr, path = heapq.heappop(pq)
        expanded += 1
        if curr == GOAL_STATE:
            return path, expanded, round(time.perf_counter() - t0, 4)

        for nxt in get_neighbors(curr):
            new_g = g + 1
            if nxt not in visited or new_g < visited[nxt]:
                visited[nxt] = new_g
                heapq.heappush(pq, (new_g + h_fn(nxt), new_g, nxt, path + [nxt]))

    return None, expanded, round(time.perf_counter() - t0, 4)
