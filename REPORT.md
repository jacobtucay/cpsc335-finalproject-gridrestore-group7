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
![check_project result](check_project.png)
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
| 2,000 | 0.0046 | |
| 4,000 | 0.0103 | 2.25 |
| 8,000 | 0.0213 | 2.06 |
| 16,000 | 0.0478 | 2.24 |
| 32,000 | 0.1045 | 2.19 |

- What ratio do you see when n doubles? Between 2.06 and 2.25, about 2.2 on average.
- Does it match the Big-O? Yes. For O(n log n), doubling n should multiply the time by 2 × log(2n) / log(n), which is a little more than 2 (about 2.1 at these sizes). A linear function would give exactly 2, and a quadratic one would give 4, so these results fit n log n. The small differences between steps come from timing noise, such as other programs running and Python's memory use for the new lists created during merging.

### Test 2: kmp_search
| n | seconds | ratio vs previous |
|---|---|---|
| 20,000 | 0.0020 | |
| 40,000 | 0.0039 | 1.96 |
| 80,000 | 0.0081 | 2.05 |
| 160,000 | 0.0231 | 2.85 |
| 320,000 | 0.0512 | 2.22 |

- What ratio do you see when n doubles? About 2 for most steps (1.96, 2.05, 2.22), with one higher step of 2.85.
- Does it match the Big-O? Yes. The pattern length m stays at 5, so O(n + m) is just O(n), and doubling the text should double the time. Three of the four ratios are close to 2. The 2.85 step is most likely timing noise from the shared cloud server the app runs on, or the larger text no longer fitting in the CPU's fastest cache. It is not because the algorithm does extra work, since the next step goes back down to 2.22 and the graph stays close to a straight line.

## 6. Greedy vs dynamic programming
Setting: shift length of 8 hours, top 30 outages as candidates.

| | Outages chosen | Hours | Restoration points |
|---|---|---|---|
| Greedy | OUT-1019 (2 h, 798), OUT-1022 (1 h, 354), OUT-1015 (3 h, 673), OUT-1004 (1 h, 14), OUT-1016 (1 h, 8) | 8 | 1,847 |
| DP | OUT-1019 (2 h, 798), OUT-1015 (3 h, 673), OUT-1028 (3 h, 503) | 8 | 1,974 |

DP restores 127 more points than greedy in the same 8 hours.

Greedy sorts the outages by points per hour and takes each one that still fits. It takes OUT-1019 (399 points per hour), then OUT-1022 (354 per hour), then OUT-1015 (about 224 per hour), which uses 6 hours. The next best outage, OUT-1028 (503 points), needs 3 hours, but only 2 are left, so greedy skips it and fills the last 2 hours with two small outages worth only 22 points together. DP sees that skipping OUT-1022 frees up enough time for OUT-1028. Those 3 hours earn 503 points with DP, compared to 376 points (354 + 14 + 8) with greedy. Greedy never goes back on an earlier choice, so it cannot make this trade. DP compares every combination of items and hours, so it always finds the best total.

## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds? 9 stops. On the live app, brute force took 0.012 seconds with 7 stops and 0.918 seconds with 9 stops. Going from 7 to 9 stops made it about 76 times slower, which is close to 9! / 7! = 72, the growth in the number of orders. Each extra stop multiplies the work by the new number of stops, so 10 stops would take about 10 × 0.918 ≈ 9 seconds, which is over the limit. This is why the app only runs brute force up to 9 stops. With 9 stops, the heuristic still found the optimal 91-minute route.
- In one example, how far was the heuristic from the exact answer? With 7 stops (Chapman Park, Placentia Flats, Harbor Heights, Euclid Row, Woods Ave, Orangewood, and Bastanchury), both the heuristic and brute force found a 90-minute route, so the heuristic was 0 minutes from the exact answer. Its route was Main Substation → Orangewood → Harbor Heights → Euclid Row → Bastanchury → Woods Ave → Placentia Flats → Chapman Park → Main Substation. Brute force had to check all 7! = 5,040 orders to prove this was the best, while the heuristic only built one route and improved it with 2-opt.
- Why can't we use brute force for 50 stops? Brute force tries every order, and 50 stops have 50! orders, which is about 3 × 10^64. Even at a billion orders per second, that would take far longer than the age of the universe. The heuristic gives a near-best route in a fraction of a second, which is good enough for a real crew.

## 8. Limitations
1. The data is simulated. Real outages change during the day, but the app plans from one fixed snapshot and does not update as crews finish repairs or new outages come in.
2. Road travel times are fixed numbers. The app does not account for traffic, closed roads from fallen trees, or more than one crew working at the same time.

## 9. Contributions
- Jacob Tucay (Student A): I wrote Parts 1, 2, 3, and 7: the hash table index with duplicate detection, merge sort, binary search (lower_bound), the min-heap priority queue with tie-breaking, and KMP string matching. I tested edge cases like empty lists, ties, and overlapping matches, set up the GitHub repository, and deployed the app on Streamlit.
- Andrew Kasanjian (Student B): I was responsible for Parts 4, 5, and 6. These include the greedy shift planner (greedy_select), the 0/1 knapsack dynamic program (dp_select), and the graph algorithms. BFS for the failure check, Dijkstra for the fastest crew routes, and Kruskal with union find for the cheapest power line network. These parts were tested with check_project.py and with edge cases such as an empty item list, zero capacity, a blocked line in both directions, and a disconnected network. I also added the greedy vs DP example from the app's 8 hour shift to the report.
