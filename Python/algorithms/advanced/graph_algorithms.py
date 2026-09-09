"""Graph algorithms - shortest paths and spanning trees."""

import heapq
from typing import Any, Dict, List, Optional, Set, Tuple


def dijkstra(
    graph: Dict[Any, List[Tuple[Any, float]]], start: Any
) -> Dict[Any, float]:
    """Dijkstra's algorithm - single-source shortest path (non-negative weights).

    Uses a min-heap to always expand the unvisited node with the smallest
    known distance.

    Args:
        graph: Adjacency list: node -> list of (neighbor, weight).
        start: The starting node.

    Returns:
        Distance to every reachable node.

    Complexity:
        Time:  O((V + E) log V)
        Space: O(V)
    """
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    visited: Set[Any] = set()
    pq: List[Tuple[float, Any]] = [(0, start)]

    while pq:
        dist, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        for neighbor, weight in graph[node]:
            new_distance = dist + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(pq, (new_distance, neighbor))
    return distances


def reconstruct_path(
    parents: Dict[Any, Any], start: Any, end: Any
) -> Optional[List[Any]]:
    """Reconstruct a shortest path from a parents map.

    Args:
        parents: Maps each node to its predecessor.
        start: The starting node.
        end: The target node.

    Returns:
        The path from start to end, or None if unreachable.
    """
    if end not in parents:
        return None
    path = []
    current = end
    while current != start:
        path.insert(0, current)
        current = parents[current]
    path.insert(0, start)
    return path


def kruskal(
    edges: List[Tuple[Any, Any, float]], vertices: List[Any]
) -> Tuple[List[Tuple[Any, Any, float]], float]:
    """Kruskal's algorithm - minimum spanning tree using union-find.

    Sorts edges by weight, adding each if it connects two different
    components. Union-Find (with path compression) tracks components.

    Args:
        edges: List of (u, v, weight) tuples.
        vertices: All vertices.

    Returns:
        (mst_edges, total_weight).

    Complexity:
        Time:  O(E log E)
        Space: O(V + E)
    """
    parent = {v: v for v in vertices}
    rank = {v: 0 for v in vertices}

    def find(x: Any) -> Any:
        if parent[x] != x:
            parent[x] = find(parent[x])  # path compression
        return parent[x]

    def union(x: Any, y: Any) -> bool:
        root_x, root_y = find(x), find(y)
        if root_x == root_y:
            return False
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1
        return True

    mst: List[Tuple[Any, Any, float]] = []
    total = 0.0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if union(u, v):
            mst.append((u, v, w))
            total += w
    return mst, total


def topological_sort(graph: Dict[Any, List[Any]]) -> Optional[List[Any]]:
    """Topological sort of a Directed Acyclic Graph (Kahn's algorithm).

    Args:
        graph: Adjacency list: node -> list of neighbours.

    Returns:
        Topological order, or None if the graph is cyclic.

    Complexity:
        Time:  O(V + E)
        Space: O(V)
    """
    indegree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            indegree[neighbor] = indegree.get(neighbor, 0) + 1

    queue = [node for node, deg in indegree.items() if deg == 0]
    import collections

    queue = collections.deque(queue)
    result: List[Any] = []

    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(graph):
        return None
    return result
