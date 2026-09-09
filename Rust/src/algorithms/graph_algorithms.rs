/// Graph algorithms - shortest paths and spanning trees.

use std::cmp::Ordering;
use std::collections::{BinaryHeap, VecDeque};

#[derive(Debug, Clone, PartialEq)]
struct Node {
    id: usize,
    distance: i64,
}

impl Eq for Node {}

impl PartialOrd for Node {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

impl Ord for Node {
    fn cmp(&self, other: &Self) -> Ordering {
        // BinaryHeap is a max-heap; invert to get a min-heap
        other.distance.cmp(&self.distance)
    }
}

/// Dijkstra's algorithm - single-source shortest path (non-negative weights).
///
/// # Args
/// - `graph`: adjacency list where graph[i] = [(j, weight), ...]
/// - `start`: starting node index.
///
/// # Returns
/// Distance to every reachable node (i64::MAX for unreachable).
///
/// # Complexity
/// - Time:  O((V + E) log V)
/// - Space: O(V)
pub fn dijkstra(graph: &[Vec<(usize, i64)>], start: usize) -> Vec<i64> {
    let n = graph.len();
    let mut distances = vec![i64::MAX; n];
    distances[start] = 0;

    let mut heap = BinaryHeap::new();
    heap.push(Node {
        id: start,
        distance: 0,
    });

    while let Some(Node { id, distance }) = heap.pop() {
        if distance > distances[id] {
            continue;
        }
        for &(neighbor, weight) in &graph[id] {
            let new_distance = distance + weight;
            if new_distance < distances[neighbor] {
                distances[neighbor] = new_distance;
                heap.push(Node {
                    id: neighbor,
                    distance: new_distance,
                });
            }
        }
    }
    distances
}

/// Topological sort of a DAG using Kahn's algorithm.
///
/// Returns `None` if the graph contains a cycle.
///
/// # Complexity
/// - Time:  O(V + E)
/// - Space: O(V)
pub fn topological_sort(graph: &[Vec<usize>]) -> Option<Vec<usize>> {
    let n = graph.len();
    let mut indegree = vec![0usize; n];
    for node in graph {
        for &neighbor in node {
            indegree[neighbor] += 1;
        }
    }

    let mut queue: VecDeque<usize> = indegree
        .iter()
        .enumerate()
        .filter(|(_, &d)| d == 0)
        .map(|(i, _)| i)
        .collect();

    let mut result = Vec::with_capacity(n);
    while let Some(node) = queue.pop_front() {
        result.push(node);
        for &neighbor in &graph[node] {
            indegree[neighbor] -= 1;
            if indegree[neighbor] == 0 {
                queue.push_back(neighbor);
            }
        }
    }

    if result.len() != n {
        return None;
    }
    Some(result)
}

/// Detect whether a graph contains a cycle.
///
/// # Complexity
/// - Time:  O(V + E)
/// - Space: O(V)
pub fn has_cycle_directed(graph: &[Vec<usize>]) -> bool {
    let n = graph.len();
    let mut visited = vec![false; n];
    let mut stack = vec![false; n];

    fn dfs(
        node: usize,
        graph: &[Vec<usize>],
        visited: &mut [bool],
        stack: &mut [bool],
    ) -> bool {
        if stack[node] {
            return true;
        }
        if visited[node] {
            return false;
        }
        visited[node] = true;
        stack[node] = true;
        for &neighbor in &graph[node] {
            if dfs(neighbor, graph, visited, stack) {
                return true;
            }
        }
        stack[node] = false;
        false
    }

    for i in 0..n {
        if dfs(i, graph, &mut visited, &mut stack) {
            return true;
        }
    }
    false
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_dijkstra() {
        // 0 -1-> 1
        // |      |
        // 4      2
        // v      v
        // 2 -1-> 3
        let graph = vec![
            vec![(1, 1), (2, 4)],
            vec![(3, 2)],
            vec![(3, 1)],
            vec![],
        ];
        let dist = dijkstra(&graph, 0);
        assert_eq!(dist[1], 1);
        assert_eq!(dist[2], 4);
        assert_eq!(dist[3], 3);
    }

    #[test]
    fn test_topological() {
        // 0 -> 1 -> 2
        // 0 -> 2
        let graph = vec![vec![1, 2], vec![2], vec![]];
        let order = topological_sort(&graph).unwrap();
        assert_eq!(order, vec![0, 1, 2]);
    }

    #[test]
    fn test_has_cycle() {
        let cyclic = vec![vec![1], vec![2], vec![0]];
        assert!(has_cycle_directed(&cyclic));

        let acyclic = vec![vec![1], vec![2], vec![]];
        assert!(!has_cycle_directed(&acyclic));
    }
}
