/**
 * Graph - nodes connected by edges, with adjacency-list representation.
 *
 * Offers both directed and undirected variants, plus BFS and DFS
 * traversals, shortest paths (BFS on unweighted graphs), and cycle
 * detection.
 *
 * @class
 * @classdesc A graph implemented with an adjacency list (Map).
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 3.0.0
 *
 * @example
 * const g = new Graph();
 * g.addVertex("A");
 * g.addVertex("B");
 * g.addEdge("A", "B");
 * g.bfs("A");   // ["A", "B"]
 */

class Graph {
    /**
     * @param {boolean} directed - True for a directed graph.
     */
    constructor(directed = false) {
        /** @type {boolean} */
        this.directed = directed;
        /** @type {Map<any, Set<any>>} adjacency list */
        this.adjacencyList = new Map();
        /** @type {number} number of edges */
        this.edgeCount = 0;
    }

    /**
     * Add a vertex (node) if it does not already exist.
     *
     * @method
     * @param {*} vertex
     * @complexity O(1)
     */
    addVertex(vertex) {
        if (!this.adjacencyList.has(vertex)) {
            this.adjacencyList.set(vertex, new Set());
        }
    }

    /**
     * Add an edge between two vertices.
     *
     * For an undirected graph the edge is added in both directions.
     * Vertices are created automatically if missing.
     *
     * @method
     * @param {*} u
     * @param {*} v
     * @complexity O(1)
     */
    addEdge(u, v) {
        this.addVertex(u);
        this.addVertex(v);
        this.adjacencyList.get(u).add(v);
        if (!this.directed) {
            this.adjacencyList.get(v).add(u);
        }
        this.edgeCount++;
    }

    /**
     * Remove an edge between two vertices.
     *
     * @method
     * @param {*} u
     * @param {*} v
     * @returns {boolean} True if the edge existed.
     * @complexity O(1)
     */
    removeEdge(u, v) {
        const success = this.adjacencyList.get(u)?.delete(v) ?? false;
        if (success) this.edgeCount--;
        if (!this.directed) {
            this.adjacencyList.get(v)?.delete(u);
        }
        return success;
    }

    /**
     * Remove a vertex and all edges connected to it.
     *
     * @method
     * @param {*} vertex
     * @returns {boolean} True if the vertex existed.
     * @complexity O(V + E)
     */
    removeVertex(vertex) {
        if (!this.adjacencyList.has(vertex)) return false;

        // Remove all edges from other vertices pointing to this one
        for (const [v, neighbours] of this.adjacencyList) {
            if (neighbours.has(vertex)) {
                neighbours.delete(vertex);
                this.edgeCount--;
            }
        }
        this.adjacencyList.delete(vertex);
        return true;
    }

    /**
     * Check whether two vertices are connected by an edge.
     *
     * @method
     * @param {*} u
     * @param {*} v
     * @returns {boolean}
     * @complexity O(1)
     */
    hasEdge(u, v) {
        return this.adjacencyList.get(u)?.has(v) ?? false;
    }

    /**
     * Return all neighbours of a vertex.
     *
     * @method
     * @param {*} vertex
     * @returns {Array<*>}
     */
    neighbors(vertex) {
        return [...(this.adjacencyList.get(vertex) ?? [])];
    }

    /**
     * Breadth-First Search from a start vertex.
     *
     * Explores in layers: all neighbours first, then neighbours of
     * neighbours. Uses a queue. Returns the traversal order.
     *
     * @method
     * @param {*} start
     * @returns {Array<*>}
     * @complexity O(V + E)
     */
    bfs(start) {
        if (!this.adjacencyList.has(start)) return [];

        const visited = new Set();
        const queue = [start];
        const order = [];

        visited.add(start);
        while (queue.length > 0) {
            const vertex = queue.shift();
            order.push(vertex);

            for (const neighbour of this.adjacencyList.get(vertex)) {
                if (!visited.has(neighbour)) {
                    visited.add(neighbour);
                    queue.push(neighbour);
                }
            }
        }
        return order;
    }

    /**
     * Depth-First Search from a start vertex.
     *
     * Goes as deep as possible before backtracking. Uses a stack
     * (implemented recursively here). Returns the traversal order.
     *
     * @method
     * @param {*} start
     * @returns {Array<*>}
     * @complexity O(V + E)
     */
    dfs(start) {
        const order = [];
        const visited = new Set();

        const explore = (vertex) => {
            if (!this.adjacencyList.has(vertex) || visited.has(vertex)) return;
            visited.add(vertex);
            order.push(vertex);
            for (const neighbour of this.adjacencyList.get(vertex)) {
                explore(neighbour);
            }
        };

        explore(start);
        return order;
    }

    /**
     * Find the shortest path (in number of edges) between two vertices
     * using BFS. Works on unweighted graphs.
     *
     * @method
     * @param {*} start
     * @param {*} end
     * @returns {Array<*>|null} The path, or null if unreachable.
     * @complexity O(V + E)
     */
    shortestPath(start, end) {
        if (start === end) return [start];

        const visited = new Set([start]);
        const queue = [[start, [start]]];

        while (queue.length > 0) {
            const [vertex, path] = queue.shift();
            for (const neighbour of this.adjacencyList.get(vertex) ?? []) {
                if (!visited.has(neighbour)) {
                    const newPath = [...path, neighbour];
                    if (neighbour === end) return newPath;
                    visited.add(neighbour);
                    queue.push([neighbour, newPath]);
                }
            }
        }
        return null;
    }

    /**
     * Detect whether the graph contains a cycle.
     *
     * Undirected: if DFS reaches an already-visited node that is not the
     * parent, there is a cycle.
     * Directed: if a back-edge points to a node on the current DFS stack.
     *
     * @method
     * @returns {boolean}
     * @complexity O(V + E)
     */
    hasCycle() {
        if (this.directed) {
            const visited = new Set();
            const recursionStack = new Set();

            const dfs = (vertex) => {
                if (recursionStack.has(vertex)) return true;
                if (visited.has(vertex)) return false;

                visited.add(vertex);
                recursionStack.add(vertex);

                for (const neighbour of this.adjacencyList.get(vertex) ?? []) {
                    if (dfs(neighbour)) return true;
                }

                recursionStack.delete(vertex);
                return false;
            };

            for (const vertex of this.adjacencyList.keys()) {
                if (dfs(vertex)) return true;
            }
            return false;
        }

        // Undirected
        const visited = new Set();

        const dfs = (vertex, parent) => {
            visited.add(vertex);
            for (const neighbour of this.adjacencyList.get(vertex) ?? []) {
                if (!visited.has(neighbour)) {
                    if (dfs(neighbour, vertex)) return true;
                } else if (neighbour !== parent) {
                    return true;
                }
            }
            return false;
        };

        for (const vertex of this.adjacencyList.keys()) {
            if (!visited.has(vertex)) {
                if (dfs(vertex, null)) return true;
            }
        }
        return false;
    }

    /**
     * Number of vertices.
     *
     * @method
     * @returns {number}
     */
    get vertexCount() {
        return this.adjacencyList.size;
    }
}

export { Graph };
