# CPSC 335 Final Project Report

## 1. Team and project
- Project option: GridRestore
- Student A (Parts 1, 2, 3, 7): Jacob Tucay
- Student B (Parts 4, 5, 6): Andrew Kasanjian
- Why we chose this project: A power grid is a real network, so the graph parts of the project fit it naturally. BFS shows which neighborhoods go dark when a line breaks, Dijkstra finds a crew's fastest route, and Kruskal finds the cheapest set of lines that keeps every area connected. Outage priorities are also easy to understand, since hospitals and fire stations clearly need power back first.

## 2. Links
- Live app (Streamlit Community Cloud): https://cpsc335-finalproject-gridrestore-group7.streamlit.app/
- GitHub repository: https://github.com/jacobtucay/cpsc335-finalproject-gridrestore-group7

## 3. Self-check result

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) expected | One pass over the n records, and each dictionary and set lookup or insert takes O(1) time on average. |
| 2 | merge_sort | O(n log n) | The list is halved about log n times, and each level of recursion does O(n) work merging. |
| 2 | lower_bound | O(log n) | Each step cuts the search range in half, so it takes about log n steps. |
| 3 | MinHeap.push / pop | O(log n) | Bubble up and bubble down move along one path of a complete binary tree, which has height log n. |
| 4 | greedy_select | O(n log n) | Sorting the items by value per weight with merge sort is O(n log n), and the walk through them is O(n). |
| 5 | dp_select | O(n · C) | The table has (n + 1) × (C + 1) cells and each one is filled in O(1) time, where C is the capacity. |
| 6 | bfs_reachable | O(V + E) | Each node enters the queue at most once, and each edge is checked once from each end. |
| 6 | dijkstra | O((V + E) log V) | Every edge can cause one heap push, and each push or pop on the heap costs O(log V). |
| 6 | mst_kruskal | O(E log E) | Sorting the edges costs O(E log E), and the union-find checks are nearly constant time per edge. |
| 7 | kmp_search | O(n + m) | Building the failure table is O(m), and the scan never moves backward in the text, so it is O(n). |
| 8 | tour_brute_force | O(n · n!) | There are n! orders of the stops, and computing the cost of each one takes O(n). |
| 8 | tour_heuristic | O(n²) + O(n³) per 2-opt pass | Nearest neighbor checks every unvisited stop at each step (O(n²)), and each 2-opt pass tries O(n²) reversals that each cost O(n) to check. |

## 5. Doubling test (Speed report tab)
### Test 1: merge_sort
| n | seconds | ratio vs previous |
|---|---|---|
| 2,000 | 0.0034 | |
| 4,000 | 0.0063 | 1.87 |
| 8,000 | 0.0133 | 2.10 |
| 16,000 | 0.0284 | 2.13 |
| 32,000 | 0.0634 | 2.24 |

- What ratio do you see when n doubles? About 2.1 to 2.2.
- Does it match the Big-O? Yes. For O(n log n), doubling n should multiply the time by 2 × log(2n) / log(n), which is a little more than 2 (about 2.1 at these sizes). A purely linear function would give exactly 2, and a quadratic one would give 4. The first ratio (1.87) is a bit low because very short runs are affected more by timing noise.

### Test 2: kmp_search
| n | seconds | ratio vs previous |
|---|---|---|
| 20,000 | 0.0020 | |
| 40,000 | 0.0036 | 1.78 |
| 80,000 | 0.0075 | 2.09 |
| 160,000 | 0.0146 | 1.94 |
| 320,000 | 0.0394 | 2.69 |

- What ratio do you see when n doubles? Close to 2 for most steps.
- Does it match the Big-O? Yes. The pattern length m stays at 5, so O(n + m) is just O(n), and doubling the text should double the time. The last ratio (2.69) is higher than expected. This is most likely because the larger text no longer fits in the CPU's fastest cache, or because of other work on the computer during the run, not because the algorithm does more steps.

## 6. Greedy vs dynamic programming
Greedy always takes the item with the best value per hour first. That can fill the shift with a high-ratio item that leaves hours unused, while a slightly lower-ratio set of items fits the hours exactly and restores more in total. DP checks every capacity for every item, so it always finds the best combination. Greedy only looks at one item at a time and never goes back on a choice.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds? 10 stops took about 4.3 seconds, and 9 stops took about 0.5 seconds. Each extra stop multiplies the time by roughly the new number of stops (10 stops is 10 times slower than 9).
- In one example, how far was the heuristic from the exact answer? The heuristic was within 1 minute of the exact answer at every size from 6 to 9 stops (for example 346 minutes vs 345 minutes with 9 stops) and found the exact answer at 5 and 10 stops. It finished in under a millisecond every time.
- Why can't we use brute force for 50 stops? Brute force tries every order, and 50 stops have 50! orders, which is about 3 × 10^64. Even at a billion orders per second, that would take far longer than the age of the universe. The heuristic gives a near-best route in a fraction of a second, which is good enough for a real crew.

## 8. Limitations
1. The data is simulated. Real outages change during the day, but the app plans from one fixed snapshot and does not update as crews finish repairs or new outages come in.
2. Road travel times are fixed numbers. The app does not account for traffic, closed roads from fallen trees, or more than one crew working at the same time.

## 9. Contributions
- Jacob Tucay (Student A): I wrote Parts 1, 2, 3, and 7: the hash table index with duplicate detection, merge sort, binary search (lower_bound), the min-heap priority queue with tie-breaking, and KMP string matching. I tested edge cases like empty lists, ties, and overlapping matches, set up the GitHub repository, and deployed the app on Streamlit.
- Andrew Kasanjian (Student B): I was responsible for Parts 4, 5, and 6. These include the greedy shift planner (greedy_select), the 0/1 knapsack dynamic program (dp_select), and the graph algorithms. BFS for the failure check, Dijkstra for the fastest crew routes, and Kruskal with union find for the cheapest power line network. These parts were tested with check_project.py and with edge cases such as an empty item list, zero capacity, a blocked line in both directions, and a disconnected network. I also added the greedy vs DP example from the app's 8 hour shift to the report.
