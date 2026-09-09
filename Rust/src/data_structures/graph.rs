/// Graph - nodes connected by edges, with adjacency-list representation.
///
/// Offers directed and undirected variants, plus BFS, DFS, shortest
/// paths (unweighted BFS), and cycle detection.
///
/// # Examples
///
/// ```
/// use dsa::data_structures::graph::Graph;
///
/// let mut g = Graph::new(false);
/// g.add_edge("A", "B");
/// g.add_edge("B", "C");
/// assert_eq!(g.bfs("A"), vec!["A", "B", "C"]);
/// ```

use std::collections::{HashMap, HashSet, VecDeque};

#[derive(Debug, Clone, Default)]
pub struct Graph<T>
where
    T: std::hash::Hash + Eq + Clone,
{
    adjacency_list: HashMap<T, HashSet<T>>,
    directed: bool,
}

impl<T: std::hash::Hash + Eq + Clone> Graph<T> {
    /// Create a new graph. `directed` selects whether edges go one way.
    pub fn new(directed: bool) -> Self {
        Graph {
            adjacency_list: HashMap::new(),
            directed,
        }
    }

    /// Add a vertex if it does not already exist.
    pub fn add_vertex(&mut self, vertex: T) {
        self.adjacency_list.entry(vertex).or_insert_with(HashSet::new);
    }

    /// Add an edge between two vertices.
    ///
    /// For an undirected graph the edge is inserted both ways.
    pub fn add_edge(&mut self, u: T, v: T) {
        self.add_vertex(u.clone());
        self.add_vertex(v.clone());
        self.adjacency_list.get_mut(&u).unwrap().insert(v.clone());
        if !self.directed {
            self.adjacency_list.get_mut(&v).unwrap().insert(u);
        }
    }

    /// Check whether two vertices are connected by an edge.
    pub fn has_edge(&self, u: &T, v: &T) -> bool {
        self.adjacency_list
            .get(u)
            .map_or(false, |neighbours| neighbours.contains(v))
    }

    /// Return the neighbour set of a vertex (empty if absent).
    pub fn neighbors(&self, vertex: &T) -> Vec<T> {
        self.adjacency_list
            .get(vertex)
            .map(|set| set.iter().cloned().collect())
            .unwrap_or_default()
    }

    /// Breadth-First Search from a start vertex.
    ///
    /// O(V + E).
    pub fn bfs(&self, start: T) -> Vec<T> {
        if !self.adjacency_list.contains_key(&start) {
            return Vec::new();
        }
        let mut visited = HashSet::new();
        let mut queue = VecDeque::new();
        let mut order = Vec::new();

        visited.insert(start.clone());
        queue.push_back(start);

        while let Some(vertex) = queue.pop_front() {
            order.push(vertex.clone());
            for neighbour in &self.adjacency_list[&vertex] {
                if visited.insert(neighbour.clone()) {
                    queue.push_back(neighbour.clone());
                }
            }
        }
        order
    }

    /// Depth-First Search from a start vertex.
    ///
    /// O(V + E).
    pub fn dfs(&self, start: T) -> Vec<T> {
        let mut order = Vec::new();
        let mut visited = HashSet::new();
        self.dfs_inner(&start, &mut visited, &mut order);
        order
    }

    fn dfs_inner(&self, vertex: &T, visited: &mut HashSet<T>, order: &mut Vec<T>) {
        if !self.adjacency_list.contains_key(vertex) || visited.contains(vertex) {
            return;
        }
        visited.insert(vertex.clone());
        order.push(vertex.clone());
        let neighbours = self.adjacency_list[vertex].clone();
        for neighbour in neighbours {
            self.dfs_inner(&neighbour, visited, order);
        }
    }

    /// Detect whether the graph contains a cycle.
    ///
    /// O(V + E).
    pub fn has_cycle(&self) -> bool {
        if self.directed {
            let mut visited = HashSet::new();
            let mut stack = HashSet::new();
            let vertices: Vec<T> = self.adjacency_list.keys().cloned().collect();
            for v in vertices {
                if self.directed_dfs(&v, &mut visited, &mut stack) {
                    return true;
                }
            }
            false
        } else {
            let mut visited = HashSet::new();
            let vertices: Vec<T> = self.adjacency_list.keys().cloned().collect();
            for v in vertices {
                if !visited.contains(&v) && self.undirected_dfs(&v, None, &mut visited) {
                    return true;
                }
            }
            false
        }
    }

    fn directed_dfs(&self, vertex: &T, visited: &mut HashSet<T>, stack: &mut HashSet<T>) -> bool {
        if stack.contains(vertex) {
            return true;
        }
        if visited.contains(vertex) {
            return false;
        }
        visited.insert(vertex.clone());
        stack.insert(vertex.clone());
        let neighbours = self.adjacency_list[vertex].clone();
        for n in neighbours {
            if self.directed_dfs(&n, visited, stack) {
                return true;
            }
        }
        stack.remove(vertex);
        false
    }

    fn undirected_dfs(
        &self,
        vertex: &T,
        parent: Option<&T>,
        visited: &mut HashSet<T>,
    ) -> bool {
        visited.insert(vertex.clone());
        let neighbours = self.adjacency_list[vertex].clone();
        for n in neighbours {
            if !visited.contains(&n) {
                if self.undirected_dfs(&n, Some(vertex), visited) {
                    return true;
                }
            } else if Some(&n) != parent {
                return true;
            }
        }
        false
    }

    /// Return the number of vertices.
    pub fn len(&self) -> usize {
        self.adjacency_list.len()
    }

    /// Return true if there are no vertices.
    pub fn is_empty(&self) -> bool {
        self.adjacency_list.is_empty()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn bfs_undirected() {
        let mut g = Graph::new(false);
        g.add_edge(1, 2);
        g.add_edge(2, 3);
        g.add_edge(1, 4);
        let order = g.bfs(1);
        assert_eq!(order.len(), 4);
        assert_eq!(order[0], 1);
    }

    #[test]
    fn has_cycle_undirected() {
        let mut g = Graph::new(false);
        g.add_edge(1, 2);
        g.add_edge(2, 3);
        assert!(!g.has_cycle());
        g.add_edge(3, 1);
        assert!(g.has_cycle());
    }

    #[test]
    fn directed_cycle() {
        let mut g = Graph::new(true);
        g.add_edge(1, 2);
        g.add_edge(2, 3);
        g.add_edge(3, 1);
        assert!(g.has_cycle());
    }
}
