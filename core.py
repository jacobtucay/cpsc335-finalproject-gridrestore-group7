"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []
    reported = set()                  # keys already put in duplicates

    for record in records:
        k = record[key]
        if k in index:                # seen before -> it's a duplicate
            if k not in reported:     # report each duplicate key only once
                duplicates.append(k)
                reported.add(k)
        else:
            index[k] = record         # first time -> keep this record

    return index, duplicates


# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    # 1) base case: 0 or 1 items is already sorted (return a copy, not the original)
    if len(items) <= 1:
        return list(items)

    # 2) split in half and sort each half recursively
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    # 3) merge: repeatedly take the smaller front item
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   # <= takes LEFT on ties -> stable
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # one half is used up; copy whatever is left of the other
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo, hi = 0, len(sorted_items)       # the answer is somewhere in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) < target:
            lo = mid + 1                # mid is too small, answer is to the right
        else:
            hi = mid                    # mid could be the answer, keep it in range
    return lo


# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        # the counter makes equal priorities come out in the order pushed
        self._a.append((priority, self._count, item))
        self._count += 1
        self._bubble_up(len(self._a) - 1)

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if not self._a:
            raise IndexError("peek from empty heap")
        priority, _, item = self._a[0]      # the root is always the smallest
        return priority, item

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        if not self._a:
            raise IndexError("pop from empty heap")
        top = self._a[0]
        last = self._a.pop()                # remove the last entry
        if self._a:                         # if anything is left,
            self._a[0] = last               # move the last entry to the top
            self._bubble_down(0)
        priority, _, item = top
        return priority, item

    # ---- helpers ----------------------------------------------------
    def _less(self, i, j):
        """True if entry i should come out before entry j."""
        return (self._a[i][0], self._a[i][1]) < (self._a[j][0], self._a[j][1])

    def _swap(self, i, j):
        self._a[i], self._a[j] = self._a[j], self._a[i]

    def _bubble_up(self, i):
        # while I'm smaller than my parent, swap with my parent
        while i > 0:
            parent = (i - 1) // 2
            if self._less(i, parent):
                self._swap(i, parent)
                i = parent
            else:
                break

    def _bubble_down(self, i):
        # while a child is smaller than me, swap with the SMALLER child
        n = len(self._a)
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self._less(left, smallest):
                smallest = left
            if right < n and self._less(right, smallest):
                smallest = right
            if smallest == i:
                break                       # heap order is fixed
            self._swap(i, smallest)
            i = smallest


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    #    order the items by value per unit of weight w/ the highest first.
    #    merge_sort puts the smallest key first so we use the negative ratio
    #    as the key. The best ratio becomes the smallest key and comes first.
    #    merge_sort is stable so equal ratios keep their original order.
    def negative_ratio(item):
        return -(item["value"] / item["weight"])

    ordered = merge_sort(items, key=negative_ratio)

    # 2) instruct to walk that order and take every item that still fits
    chosen_ids = []
    total_value = 0
    total_weight = 0
    for item in ordered:
        if total_weight + item["weight"] <= capacity:   # checks if it still fits
            chosen_ids.append(item["id"])
            total_value += item["value"]
            total_weight += item["weight"]
        # an item that does not fit is skipped and we continue walking
        # a lighter item later in the order may still fit

    return chosen_ids, total_value, total_weight

# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    if capacity < 0:              # a negative capacity 
        capacity = 0
    n = len(items)

    # best[i][c] = best total value using only the first i items with capacity c
    # the table has n + 1 rows and capacity + 1 columns 
    # starts with all zeros so row 0 is already correct
    best = []
    for i in range(n + 1):
        best.append([0] * (capacity + 1))

    # fills the table one row at a time
    for i in range(1, n + 1):
        weight = items[i - 1]["weight"]      # item i is stored at index i - 1
        value = items[i - 1]["value"]
        for c in range(capacity + 1):
            best[i][c] = best[i - 1][c]                  # skip item i
            if weight <= c:                              # take it if it fits
                value_if_taken = best[i - 1][c - weight] + value
                if value_if_taken > best[i][c]:
                    best[i][c] = value_if_taken          # determines taking it is better

    # walk back from best[n][capacity] to find which items were taken
    chosen_ids = []
    total_weight = 0
    c = capacity
    for i in range(n, 0, -1):                # starts at the last item first
        if best[i][c] != best[i - 1][c]:     # the value changed so item i was taken
            item = items[i - 1]
            chosen_ids.append(item["id"])
            total_weight += item["weight"]
            c -= item["weight"]              # the rest must fit in what is left

    chosen_ids.reverse()                     # flips to items proper order
    total_value = best[n][capacity]          # determines the bottom right cell is the best total
    return chosen_ids, total_value, total_weight


# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    def is_blocked(a, b):
        """True if the edge between a and b is the blocked one (either direction)."""
        if blocked_edge is None:
            return False
        u, v = blocked_edge
        return (a == u and b == v) or (a == v and b == u)

    hops = {start: 0}             # node points number of hops from start
    queue = deque([start])        # nodes waiting to be explored with the oldest first

    while queue:
        node = queue.popleft()                    # takes the oldest waiting node
        for neighbor, _weight in graph.get(node, []):
            if is_blocked(node, neighbor):
                continue                          # this edge may not be used
            if neighbor not in hops:              # first time we reach this node
                hops[neighbor] = hops[node] + 1   # one hop further than node
                queue.append(neighbor)

    return hops


def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}             # best distance found so far to each node
    prev = {start: None}          # the node just before it on that best path
    done = set()                  # nodes whose shortest distance is final

    heap = MinHeap()
    heap.push(0, start)           # priority = distance from start

    while len(heap) > 0:
        d, node = heap.pop()                      # closest node not finished yet
        if node in done:
            continue                              # old entry for a finished node
        done.add(node)

        for neighbor, weight in graph.get(node, []):
            new_dist = d + weight                 # distance if we go through node
            if neighbor not in dist or new_dist < dist[neighbor]:
                dist[neighbor] = new_dist         # found a shorter way and to record it
                prev[neighbor] = node
                heap.push(new_dist, neighbor)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    # parent[x] leads toward the leader of the group x is in
    # At the start every node is alone so every node is its own leader
    parent = {}
    for node in nodes:
        parent[node] = node

    def find(x):
        """Return the leader of the group that x belongs to."""
        if x not in parent:                   # a node missing from nodes starts alone
            parent[x] = x
        while parent[x] != x:
            parent[x] = parent[parent[x]]     # skips a step next time
            x = parent[x]
        return x

    # sorts the edges by cost, cheapest first
    def edge_cost(edge):
        return edge[2]

    ordered = merge_sort(edges, key=edge_cost)

    # add each edge whose two ends are in different groups
    tree_edges = []
    total_cost = 0
    for u, v, cost in ordered:
        leader_u = find(u)
        leader_v = find(v)
        if leader_u != leader_v:              # different groups means no loop is made
            parent[leader_u] = leader_v       # merges the two groups into one
            tree_edges.append((u, v, cost))
            total_cost += cost
        # same leader, u and v are already connected so this edge
        # would close a loop and we skip it

    return tree_edges, total_cost

# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    m = len(pattern)
    if m == 0:
        return []

    # 1) failure table
    fail = [0] * m
    k = 0                                  # length of the current matched prefix
    for i in range(1, m):
        while k > 0 and pattern[i] != pattern[k]:
            k = fail[k - 1]                # fall back to a shorter prefix
        if pattern[i] == pattern[k]:
            k += 1
        fail[i] = k

    # 2) scan the text once
    matches = []
    k = 0                                  # how many pattern chars match right now
    for i in range(len(text)):
        while k > 0 and text[i] != pattern[k]:
            k = fail[k - 1]                # mismatch: shift the pattern, not the text
        if text[i] == pattern[k]:
            k += 1
        if k == m:                         # full match ends at i
            matches.append(i - m + 1)
            k = fail[k - 1]                # keep going -> allows overlapping matches
    return matches


# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if not stops:
        return [start], 0

    best_order, best_cost = None, None
    for perm in permutations(stops):           # every possible order: n! of them
        order = [start] + list(perm)
        cost = tour_cost(order, dist)
        if best_cost is None or cost < best_cost:   # strict < keeps the first best on ties
            best_order, best_cost = order, cost
    return best_order, best_cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if not stops:
        return [start], 0

    # 1) nearest neighbor: always drive to the closest place we haven't visited
    order = [start]
    unvisited = list(stops)
    current = start
    while unvisited:
        nearest = unvisited[0]
        for s in unvisited[1:]:
            if dist[current][s] < dist[current][nearest]:
                nearest = s
        order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # 2) 2-opt: reverse a middle segment whenever that makes the tour shorter
    best_cost = tour_cost(order, dist)
    improved = True
    while improved:                             # stop when a full pass finds nothing better
        improved = False
        for i in range(1, len(order) - 1):      # i >= 1 so start stays first
            for j in range(i + 1, len(order)):
                candidate = order[:i] + order[i:j + 1][::-1] + order[j + 1:]
                cost = tour_cost(candidate, dist)
                if cost < best_cost:
                    order, best_cost = candidate, cost
                    improved = True
    return order, best_cost


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
