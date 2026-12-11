# Shortest Path Blitz

Fastest Python 3.13 single-source shortest path solver for make.fun bounty `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6` ($2, fastest exact solvers share the prize).

Input: N M Q, then M directed edges `u v w` (non-negative weights), then Q queries `s t`. Output: one line per query, the exact minimum weight from s to t, or -1 if unreachable.

Method: Dijkstra per distinct source (binary heap), early exit once all that source's targets are settled. Standard library only, no network.

Run: `python3 main.py < input.txt`
