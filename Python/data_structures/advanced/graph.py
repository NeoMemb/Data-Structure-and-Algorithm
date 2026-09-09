"""Graph - nodes connected by edges, with adjacency-list representation.

Offers both directed and undirected variants, plus BFS and DFS
traversals, shortest paths (BFS on unweighted graphs), and cycle
detection.
"""

from collections import deque
from typing import Any, Deque, Dict, List, Optional, Set, Tuple


class Graph:
    """A graph implemented with an adjacency list (dict of sets).

    Attributes:
        directed: True if edges only go one way.
        adjacency_list: Maps each vertex to its set of neighbours.
    """

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self.adjacency_list: Dict[Any, Set[Any]] = {}
        self._edge_count = 0

    def add_vertex(self, vertex: Any) -> None:
        """Add a vertex if it does not already exist.

        Complexity:
            O(1).
        """
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = set()

    def add_edge(self, u: Any, v: Any) -> None:
        """Add an edge between two vertices.

        For an undirected graph the edge is added in both directions.

        Complexity:
            O(1).
        """
        self.add_vertex(u)
        self.add_vertex(v)
        self.adjacency_list[u].add(v)
        if not self.directed:
            self.adjacency_list[v].add(u)
        self._edge_count += 1

    def remove_edge(self, u: Any, v: Any) -> bool:
        """Remove an edge between two vertices.

        Returns:
            True if the edge existed.

        Complexity:
            O(1).
        """
        if u in self.adjacency_list and v in self.adjacency_list[u]:
            self.adjacency_list[u].remove(v)
            if not self.directed:
                self.adjacency_list[v].remove(u)
            self._edge_count -= 1
            return True
        return False

    def remove_vertex(self, vertex: Any) -> bool:
        """Remove a vertex and all edges connected to it.

        Returns:
            True if the vertex existed.

        Complexity:
            O(V + E).
        """
        if vertex not in self.adjacency_list:
            return False
        for v, neighbours in self.adjacency_list.items():
            if vertex in neighbours:
                neighbours.remove(vertex)
                self._edge_count -= 1
        del self.adjacency_list[vertex]
        return True

    def has_edge(self, u: Any, v: Any) -> bool:
        """Check whether two vertices are connected by an edge."""
        return u in self.adjacency_list and v in self.adjacency_list[u]

    def neighbors(self, vertex: Any) -> List[Any]:
        """Return all neighbours of a vertex."""
        return list(self.adjacency_list.get(vertex, set()))

    def bfs(self, start: Any) -> List[Any]:
        """Breadth-First Search from a start vertex.

        Explores in layers: all neighbours first, then neighbours of
        neighbours, using a queue.

        Args:
            start: The starting vertex.

        Returns:
            Traversal order.

        Complexity:
            O(V + E).
        """
        if start not in self.adjacency_list:
            return []
        visited: Set[Any] = set()
        queue: Deque[Any] = deque([start])
        order: List[Any] = []
        visited.add(start)

        while queue:
            vertex = queue.popleft()
            order.append(vertex)
            for neighbour in self.adjacency_list[vertex]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return order

    def dfs(self, start: Any) -> List[Any]:
        """Depth-First Search from a start vertex.

        Goes as deep as possible before backtracking.

        Args:
            start: The starting vertex.

        Returns:
            Traversal order.

        Complexity:
            O(V + E).
        """
        order: List[Any] = []
        visited: Set[Any] = set()

        def explore(vertex: Any) -> None:
            if vertex not in self.adjacency_list or vertex in visited:
                return
            visited.add(vertex)
            order.append(vertex)
            for neighbour in self.adjacency_list[vertex]:
                explore(neighbour)

        explore(start)
        return order

    def shortest_path(self, start: Any, end: Any) -> Optional[List[Any]]:
        """Shortest path (in number of edges) using BFS.

        Works on unweighted graphs.

        Args:
            start: The starting vertex.
            end: The target vertex.

        Returns:
            The path, or None if unreachable.

        Complexity:
            O(V + E).
        """
        if start == end:
            return [start]
        if start not in self.adjacency_list:
            return None

        visited: Set[Any] = {start}
        queue: Deque[Tuple[Any, List[Any]]] = deque([(start, [start])])

        while queue:
            vertex, path = queue.popleft()
            for neighbour in self.adjacency_list[vertex]:
                if neighbour not in visited:
                    new_path = path + [neighbour]
                    if neighbour == end:
                        return new_path
                    visited.add(neighbour)
                    queue.append((neighbour, new_path))
        return None

    def has_cycle(self) -> bool:
        """Detect whether the graph contains a cycle.

        Undirected: if DFS reaches an already-visited node that is not
        the parent, there is a cycle.
        Directed: if a back-edge points to a node on the DFS stack.

        Returns:
            True if a cycle exists.

        Complexity:
            O(V + E).
        """
        if self.directed:
            visited: Set[Any] = set()
            stack: Set[Any] = set()

            def dfs(vertex: Any) -> bool:
                if vertex in stack:
                    return True
                if vertex in visited:
                    return False
                visited.add(vertex)
                stack.add(vertex)
                for neighbour in self.adjacency_list[vertex]:
                    if dfs(neighbour):
                        return True
                stack.remove(vertex)
                return False

            return any(dfs(v) for v in self.adjacency_list)

        visited = set()

        def dfs(vertex: Any, parent: Optional[Any]) -> bool:
            visited.add(vertex)
            for neighbour in self.adjacency_list[vertex]:
                if neighbour not in visited:
                    if dfs(neighbour, vertex):
                        return True
                elif neighbour != parent:
                    return True
            return False

        return any(
            v not in visited and dfs(v, None) for v in self.adjacency_list
        )

    @property
    def vertex_count(self) -> int:
        """Number of vertices."""
        return len(self.adjacency_list)

    @property
    def edge_count(self) -> int:
        """Number of edges."""
        return self._edge_count

    def __repr__(self) -> str:
        return (
            f"Graph(directed={self.directed}, "
            f"vertices={list(self.adjacency_list.keys())})"
        )
