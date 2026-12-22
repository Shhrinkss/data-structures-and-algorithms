"""Graph with BFS, DFS and Dijkstra.

I store the graph as an adjacency list: a dict from each vertex to a
list of (neighbour, weight) pairs. Vertices can be any hashable value
(strings, numbers, tuples...).
"""

import heapq
from collections import deque


class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self._adjacency = {}

    def add_vertex(self, vertex):
        if vertex not in self._adjacency:
            self._adjacency[vertex] = []

    def add_edge(self, start, end, weight=1):
        """Add an edge. Missing vertices are created automatically."""
        self.add_vertex(start)
        self.add_vertex(end)
        self._adjacency[start].append((end, weight))
        if not self.directed:
            self._adjacency[end].append((start, weight))

    def neighbors(self, vertex):
        """List of (neighbour, weight) pairs for a vertex."""
        return list(self._adjacency.get(vertex, []))

    def vertices(self):
        return list(self._adjacency.keys())

    def bfs(self, start):
        """Breadth-first order from `start`, visiting level by level."""
        if start not in self._adjacency:
            return []
        visited = {start}
        order = []
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbour, _weight in self._adjacency[vertex]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return order

    def dfs(self, start):
        """Depth-first order from `start` (recursive version)."""
        if start not in self._adjacency:
            return []
        visited = set()
        order = []

        def visit(vertex):
            visited.add(vertex)
            order.append(vertex)
            for neighbour, _weight in self._adjacency[vertex]:
                if neighbour not in visited:
                    visit(neighbour)

        visit(start)
        return order

    def dijkstra(self, start):
        """Shortest distance from `start` to every reachable vertex.

        Works with non-negative weights. Unreachable vertices are
        simply not in the returned dict.
        """
        if start not in self._adjacency:
            return {}
        distances = {start: 0}
        # (distance, counter, vertex) - the counter avoids comparing
        # vertices when two distances are equal.
        counter = 0
        heap = [(0, counter, start)]
        while heap:
            distance, _counter, vertex = heapq.heappop(heap)
            if distance > distances.get(vertex, float("inf")):
                continue  # old, worse entry for this vertex; skip it
            for neighbour, weight in self._adjacency[vertex]:
                new_distance = distance + weight
                if new_distance < distances.get(neighbour, float("inf")):
                    distances[neighbour] = new_distance
                    counter += 1
                    heapq.heappush(heap, (new_distance, counter, neighbour))
        return distances

    def shortest_path(self, start, goal):
        """Return (distance, path) for the cheapest route, or
        (None, []) if the goal cannot be reached."""
        if start not in self._adjacency or goal not in self._adjacency:
            return None, []
        distances = {start: 0}
        previous = {}
        counter = 0
        heap = [(0, counter, start)]
        while heap:
            distance, _counter, vertex = heapq.heappop(heap)
            if distance > distances.get(vertex, float("inf")):
                continue
            if vertex == goal:
                break
            for neighbour, weight in self._adjacency[vertex]:
                new_distance = distance + weight
                if new_distance < distances.get(neighbour, float("inf")):
                    distances[neighbour] = new_distance
                    previous[neighbour] = vertex
                    counter += 1
                    heapq.heappush(heap, (new_distance, counter, neighbour))
        if goal not in distances:
            return None, []
        # Walk backwards from the goal to rebuild the path.
        path = [goal]
        while path[-1] != start:
            path.append(previous[path[-1]])
        path.reverse()
        return distances[goal], path

    def __contains__(self, vertex):
        return vertex in self._adjacency

    def __len__(self):
        return len(self._adjacency)
