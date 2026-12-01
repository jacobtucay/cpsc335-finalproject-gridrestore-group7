# GridRestore

**Live app:** https://cpsc335-finalproject-gridrestore-group7.streamlit.app/

GridRestore is a power restoration planner for a city after a windstorm. It helps a utility decide which outages to fix first, which homes lose power when a line breaks, how to plan a repair crew's shift, and the fastest route for a crew through its outages. Every feature is built on a classic algorithm written from scratch in Python, with no built-in sorting, heap, or search shortcuts.

Built for CPSC 335 Algorithm Engineering at Cal State Fullerton (Fall 2026). All data is simulated.

## Features and the algorithms behind them

| Tab | What it does | Algorithm | Time |
|---|---|---|---|
| 1. Records & lookup | Look up any customer meter instantly and flag duplicate records | Hash table | O(n) to build, O(1) lookup |
| 2. Sort & search | Sort outages by report time and find all outages after a given time | Merge sort + binary search | O(n log n), O(log n) |
| 3. Priority queue | Dispatch queue: hospitals first, then fire stations, schools, businesses, homes | Binary min-heap | O(log n) per push/pop |
| 4–5. Greedy vs DP | Plan a crew's shift for the most restoration value | Greedy vs 0/1 knapsack DP | O(n log n) vs O(n · capacity) |
| 6. Routes & network | Which areas go dark when a line breaks, fastest crew routes, cheapest grid backbone | BFS, Dijkstra, Kruskal MST | O(V + E), O((V + E) log V), O(E log E) |
| 7. Text scan | Flag customer messages that mention "sparking", "line down", and other danger words | Knuth-Morris-Pratt | O(n + m) |
| 8. Route optimizer | A crew's shortest loop through its outages (Traveling Salesman, NP-hard) | Brute force vs nearest neighbor + 2-opt | O(n!) vs polynomial |
| Speed report | Doubling test: double the input size and compare the time ratio to the Big-O | Empirical timing | |

## Run it locally

```
pip install -r requirements.txt
streamlit run app.py          # the app opens in your browser
python check_project.py       # self-check of all 8 parts
python main.py --demo         # every part, printed in the terminal
```

On Mac use `pip3` / `python3`. If `streamlit` is "not found", use `python -m streamlit run app.py`.

## Project structure

| File | What it is |
|---|---|
| core.py | The algorithm engine: all 8 parts |
| app.py | Streamlit app, one tab per part |
| theme.py, glue.py | Connect the GridRestore data to the algorithms |
| main.py | Terminal demo |
| check_project.py, tests/ | Self-check and tests |
| data/outages.json | Simulated outage, map, and message data |

## Team

- Jacob Tucay: Parts 1, 2, 3, 7 (hash table, merge sort, binary search, min-heap, KMP)
- Andrew Kasanjian: Parts 4, 5, 6 (greedy, dynamic programming, BFS, Dijkstra, Kruskal)
- Together: Part 8 (TSP), deployment, report
