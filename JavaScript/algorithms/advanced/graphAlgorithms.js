/**
 * Graph algorithms - shortest paths and spanning trees.
 *
 * @module graphAlgorithms
 * @author Ariori Abdulrafiu
 * @version 1.0
 * @since 3.0.0
 */

/**
 * Dijkstra's algorithm - single-source shortest path on weighted graphs.
 *
 * Requires non-negative edge weights. Uses a priority queue (min-heap)
 * to always expand the unvisited node with the smallest known distance.
 *
 * Greedy but provably optimal for non-negative weights.
 *
 * @param {Object} graph  adjacency list: { node: [[neighbor, weight], ...] }
 * @param {string} start
 * @returns {Map<string, number>} Distance to every reachable node.
 * @complexity Time O((V + E) log V), Space O(V)
 */
function dijkstra(graph, start) {
    // Object keys are strings; coerce start so lookups are consistent.
    start = String(start);
    const distances = new Map();
    const visited = new Set();
    const pq = new MinHeap();

    // Initialize distances to Infinity
    for (const node of Object.keys(graph)) {
        distances.set(node, Infinity);
    }
    distances.set(start, 0);
    pq.push(start, 0);

    while (!pq.isEmpty()) {
        const { node } = pq.pop();

        if (visited.has(node)) continue;
        visited.add(node);

        for (const [neighbor, weight] of graph[node]) {
            const strNeighbor = String(neighbor);
            const newDistance = distances.get(node) + weight;
            if (newDistance < distances.get(strNeighbor)) {
                distances.set(strNeighbor, newDistance);
                pq.push(strNeighbor, newDistance);
            }
        }
    }
    return distances;
}

/**
 * Reconstruct a path from Dijkstra/other shortest-path parent maps.
 *
 * @param {Map<string,string>} parents  child -> parent
 * @param {string} start
 * @param {string} end
 * @returns {Array<string>|null} The path, or null if unreachable.
 */
function reconstructPath(parents, start, end) {
    if (!parents.has(end)) return null;
    const path = [];
    let current = end;
    while (current !== start) {
        path.unshift(current);
        current = parents.get(current);
    }
    path.unshift(start);
    return path;
}

/**
 * Kruskal's algorithm - minimum spanning tree using union-find.
 *
 * Sorts all edges by weight, then adds them one by one if they connect
 * two different components. Union-Find tracks components.
 *
 * @param {Array<{u: *, v: *, w: number}>} edges
 * @param {Array<*>} vertices
 * @returns {{edges: Array, totalWeight: number}}
 * @complexity Time O(E log E), Space O(V + E)
 */
function kruskal(edges, vertices) {
    const sorted = [...edges].sort((a, b) => a.w - b.w);
    const parent = new Map();
    const rank = new Map();

    for (const v of vertices) {
        parent.set(v, v);
        rank.set(v, 0);
    }

    const find = (x) => {
        if (parent.get(x) !== x) {
            parent.set(x, find(parent.get(x))); // path compression
        }
        return parent.get(x);
    };

    const union = (x, y) => {
        const rootX = find(x);
        const rootY = find(y);
        if (rootX === rootY) return false;
        if (rank.get(rootX) < rank.get(rootY)) {
            parent.set(rootX, rootY);
        } else if (rank.get(rootX) > rank.get(rootY)) {
            parent.set(rootY, rootX);
        } else {
            parent.set(rootY, rootX);
            rank.set(rootX, rank.get(rootX) + 1);
        }
        return true;
    };

    const mstEdges = [];
    let totalWeight = 0;
    for (const edge of sorted) {
        if (union(edge.u, edge.v)) {
            mstEdges.push(edge);
            totalWeight += edge.w;
        }
    }
    return { edges: mstEdges, totalWeight };
}

/**
 * Topological Sort - order vertices so every edge u -> v has u before v.
 *
 * Only valid for Directed Acyclic Graphs (DAGs). Uses Kahn's algorithm
 * with an in-degree table and a queue of zero-in-degree nodes.
 *
 * @param {Object} graph  adjacency list: { node: [neighbors] }
 * @returns {Array<string>|null} Topological order, or null if cyclic.
 * @complexity Time O(V + E), Space O(V)
 */
function topologicalSort(graph) {
    const indegree = new Map();
    for (const node of Object.keys(graph)) {
        indegree.set(node, 0);
    }
    for (const node of Object.keys(graph)) {
        for (const neighbor of graph[node]) {
            indegree.set(neighbor, (indegree.get(neighbor) ?? 0) + 1);
        }
    }

    const queue = [];
    for (const [node, deg] of indegree) {
        if (deg === 0) queue.push(node);
    }

    const result = [];
    while (queue.length > 0) {
        const node = queue.shift();
        result.push(node);
        for (const neighbor of graph[node]) {
            indegree.set(neighbor, indegree.get(neighbor) - 1);
            if (indegree.get(neighbor) === 0) queue.push(neighbor);
        }
    }

    // If result doesn't contain all nodes, there was a cycle
    if (result.length !== Object.keys(graph).length) return null;
    return result;
}

/**
 * A minimal binary min-heap for Dijkstra's priority queue.
 * @private
 */
class MinHeap {
    constructor() {
        this.heap = [];
    }

    push(node, priority) {
        this.heap.push({ node, priority });
        this._bubbleUp(this.heap.length - 1);
    }

    pop() {
        if (this.isEmpty()) return null;
        const min = this.heap[0];
        const last = this.heap.pop();
        if (this.heap.length > 0) {
            this.heap[0] = last;
            this._bubbleDown(0);
        }
        return min;
    }

    isEmpty() {
        return this.heap.length === 0;
    }

    _bubbleUp(index) {
        const element = this.heap[index];
        while (index > 0) {
            const parentIndex = Math.floor((index - 1) / 2);
            const parent = this.heap[parentIndex];
            if (element.priority >= parent.priority) break;
            this.heap[index] = parent;
            index = parentIndex;
        }
        this.heap[index] = element;
    }

    _bubbleDown(index) {
        const length = this.heap.length;
        const element = this.heap[index];
        while (true) {
            let leftChildIndex = 2 * index + 1;
            let rightChildIndex = 2 * index + 2;
            let swapIndex = null;

            if (leftChildIndex < length) {
                if (this.heap[leftChildIndex].priority < element.priority) {
                    swapIndex = leftChildIndex;
                }
            }
            if (rightChildIndex < length) {
                const rightPriority = this.heap[rightChildIndex].priority;
                if (
                    (swapIndex === null &&
                        rightPriority < element.priority) ||
                    (swapIndex !== null &&
                        rightPriority < this.heap[swapIndex].priority)
                ) {
                    swapIndex = rightChildIndex;
                }
            }
            if (swapIndex === null) break;
            this.heap[index] = this.heap[swapIndex];
            this.heap[swapIndex] = element;
            index = swapIndex;
        }
    }
}

export { dijkstra, reconstructPath, kruskal, topologicalSort };
