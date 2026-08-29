from collections import defaultdict, deque
import heapq

# ==============================================================================
# GRAPHS
# ==============================================================================

## Graph: A collection of nodes and edges.
## Directed Graph: Each edge has a direction.
## Directed Acyclic Graph (DAG): Each edge has a direction and no cycles.
## Undirected Graph: Each edge has no direction.
## Weighted Graph: Each edge has a weight/cost.
## Unweighted Graph: Each edge has no weight.


"""
Notation:
V = number of vertices
E = number of edges

+--------------------------------------+---------------------------------------+-----------------------------+-----------------------------+
| Problem Type                         | Preferred Algorithm                   | Time Complexity             | Space Complexity            |
+--------------------------------------+---------------------------------------+-----------------------------+-----------------------------+
| Traversal                            | BFS / DFS                             | O(V + E)                    | O(V)                        |
| Connected Components                 | BFS / DFS / DSU                       | O(V + E) / near O(E alpha)  | O(V)                        |
| Shortest path (unweighted)           | BFS                                   | O(V + E)                    | O(V)                        |
| Shortest path (weighted, no negative)| Dijkstra (heap)                       | O((V + E) log V)            | O(V)                        |
| Shortest path (negative edges)       | Bellman-Ford                          | O(V * E)                    | O(V)                        |
| All-pairs shortest path              | Floyd-Warshall                        | O(V^3)                      | O(V^2)                      |
| DAG dependency ordering              | Topological Sort (Kahn / DFS)         | O(V + E)                    | O(V)                        |
| Cycle detection (undirected)         | DFS parent-tracking / DSU             | O(V + E)                    | O(V)                        |
| Cycle detection (directed)           | DFS recursion stack / Kahn            | O(V + E)                    | O(V)                        |
| Minimum Spanning Tree                | Kruskal / Prim                        | O(E log E) / O(E log V)     | O(V + E) / O(V)             |
| Bipartite check                      | BFS/DFS 2-coloring                    | O(V + E)                    | O(V)                        |
| 0/1 weights shortest path            | 0-1 BFS (deque)                       | O(V + E)                    | O(V)                        |
+--------------------------------------+---------------------------------------+-----------------------------+-----------------------------+

Key senior-level expectations:
- Explain tradeoffs, not only the final code.
- Handle disconnected graphs and edge cases deliberately.
- Return reusable outputs (distance + parent) for reconstruction.
- Be explicit about directed vs undirected assumptions.
"""


# ------------------------------------------------------------------------------
# 1) REPRESENTATIONS: ADJACENCY LIST
# ------------------------------------------------------------------------------
# For integer-labeled graphs (0..n-1), an adjacency list is often simplest and most efficient.
# If the node identifiers are strings or arbitrary objects, use a dictionary instead.
""" 
Unweighted format:
	edges = [(u, v), ...]
	adj[u] -> [v1, v2, ...]
"""
def build_adj_list_unweighted_directed(num_nodes, edges):
	adj = [[] for _ in range(num_nodes)]
	## adj = defaultdict(list)
	for u, v in edges:
		adj[u].append(v)
	return adj

def build_adj_list_unweighted_undirected(edges):
	adj = defaultdict(list)
	for u, v in edges:
		adj[u].append(v)
		adj[v].append(u)
	return adj

"""
Weighted format:
	edges = [(u, v, w), ...]
	adj[u] -> [(v1, w1), (v2, w2), ...]
"""
def build_adj_list_weighted_directed(num_nodes, edges):
	adj = [[] for _ in range(num_nodes)]
	# adj = defaultdict(list)
	for u, v, w in edges:
		adj[u].append((v, w))
	return adj

def build_adj_list_weighted_undirected(edges):
	adj = defaultdict(list)
	for u, v, w in edges:
		adj[u].append((v, w))
		adj[v].append((u, w))
	return adj


# ------------------------------------------------------------------------------
# 2) BFS / DFS TEMPLATES
# ------------------------------------------------------------------------------
def bfs_traversal(adj, start):
	"""Standard BFS traversal order from one source."""
	visited = set([start])
	order = []
	q = deque([start])

	while q:
		node = q.popleft()
		order.append(node)
		for neighbor in adj[node]:
			if neighbor not in visited:
				visited.add(neighbor)
				q.append(neighbor)
	return order


def dfs_iterative(adj, start):
	"""Iterative DFS avoids recursion depth limits."""
	visited = set([start])
	order = []
	st = [start]

	while st:
		node = st.pop()
		order.append(node)

		# Reverse if you want behavior closer to recursive DFS for stable ordering.
		for neighbor in reversed(adj[node]):
			if neighbor not in visited:
				visited.add(neighbor)
				st.append(neighbor)

	return order


def dfs_recursive(adj, start):
	visited = set()
	order = []

	def dfs(node):
		visited.add(node)
		order.append(node)
		for neighbor in adj[node]:
			if neighbor not in visited:
				dfs(neighbor)

	dfs(start)
	return order


# ------------------------------------------------------------------------------
# 3) CONNECTED COMPONENTS (UNDIRECTED)
# ------------------------------------------------------------------------------
def connected_components(adj):
	# Example input: adj = [[1, 2], [0], [0], [4], [3], []]
	"""Return list of components, each component is a list of vertices that have a path to each other."""
	n = len(adj)
	visited = [False] * n
	components = []

	for src in range(n):
		# Skip nodes that were already traversed and grouped into a previous component
		if visited[src]:
			continue

		# Unvisited node means a new component. Start BFS/DFS from it to find all nodes in this component.
		new_component = []
		q = deque([src])
		visited[src] = True
		while q:
			node = q.popleft()
			new_component.append(node)
			for neighbor in adj[node]:
				if not visited[neighbor]:
					visited[neighbor] = True
					q.append(neighbor)
		components.append(new_component)

	return components
# Example output: [[0, 1, 2], [3, 4], [5]]


# ------------------------------------------------------------------------------
# 4) CYCLE DETECTION
# ------------------------------------------------------------------------------


# ------ UNDIRECTED GRAPH CYCLE DETECTION --------------
# For undirected graphs, the key is to track the immediate parent of each node. 
# If we see a visited neighbor that is not the parent, we have a cycle.


def has_cycle_undirected_dfs(adj):
	n = len(adj)
	visited = [False] * n

	def dfs(node, parent):
		visited[node] = True
		for neighbor in adj[node]:
			if not visited[neighbor]:
				if dfs(neighbor, node):
					return True
			elif neighbor != parent:
				return True
		return False

	# Iterate through all nodes to handle disconnected graph components
	for i in range(n):
		if not visited[i] and dfs(i, -1):
			return True
	return False

## The idea is similar to DFS: track the parent of each node. If we encounter a visited neighbor that is not the parent, a cycle exists.
def has_cycle_undirected_bfs(num_nodes: int, edges: list[list[int]]) -> bool:
    # 1. Build the adjacency list
    adj_list = defaultdict(list)
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
        
    visited = [False] * num_nodes
    
    # 2. Helper function to run BFS from a given start node
    def bfs(start_node: int) -> bool:
        # Queue stores: (current_node, parent_node)
        # We use -1 to indicate the start node has no parent
        q = deque([(start_node, -1)])
        visited[start_node] = True
        
        while q:
            curr, parent = q.popleft()
            
            for neighbor in adj_list[curr]:
                if not visited[neighbor]:
                    # Unvisited: Mark it and add to queue with 'curr' as its parent
                    visited[neighbor] = True
                    q.append((neighbor, curr))
                elif neighbor != parent:
                    # Visited AND it's not the node we just came from!
                    # The ripples crashed into each other. Cycle detected.
                    return True
                    
        return False

    # 3. Iterate through all nodes to handle disconnected graph components
    for i in range(num_nodes):
        if not visited[i]:
            if bfs(i):
                return True
                
    return False

# Example Usage
# 0 -- 1 -- 2 -- 0 (Triangle cycle)
edges_with_cycle = [[0, 1], [1, 2], [2, 0]]
print(has_cycle_undirected_bfs(3, edges_with_cycle)) # Output: True


# ------ DIRECTED GRAPH CYCLE DETECTION --------------
# For directed graphs, we can use a 3-color DFS approach or Kahn's algorithm (BFS) for topological sorting.

def find_cycle_directed_dfs(adj):
    """
	3-color DFS approach:
	0 = unvisited, 1 = visiting (in recursion stack), 2 = done
    Returns a list of nodes forming a cycle, or an empty list if no cycle exists.
    """
    n = len(adj)
    color = [0] * n
    path_stack = []  # This tracks our current active path

    def dfs(node):
        color[node] = 1
        path_stack.append(node)  # Add node to our active path

        for neighbor in adj[node]:
            # CYCLE DETECTED!
            if color[neighbor] == 1:
                # Find where the cycle started in our path stack
                start_index = path_stack.index(neighbor)
                # The cycle is everything from that start node to the current end
                return path_stack[start_index:]
            
            # Keep exploring
            if color[neighbor] == 0:
                cycle = dfs(neighbor)
                if cycle:  # If a cycle was found deeper down, bubble it up
                    return cycle
                    
        color[node] = 2
        path_stack.pop()  # Backtrack: remove node from active path
        return []

    # Check all components
    for i in range(n):
        if color[i] == 0:
            cycle = dfs(i)
            if cycle:
                return cycle
                
    return []

# --- Example Usage ---
# 0 -> 1 -> 2 -> 3 -> 1 (Cycle is 1-2-3)
# 4 -> 5 (No cycle)
print(find_cycle_directed_dfs(adj_list)) 
# Output: [1, 2, 3]


## We can use BFS with Kahn's algorithm for topological sorting to detect cycles in a directed graph. 
# If we cannot process all nodes (i.e., some nodes remain with non-zero in-degree), then a cycle exists.
"""If you need to know exactly which path formed the cycle use DFS (3-color), else use Kahn's algorithm"""
def has_cycle_directed_bfs(num_nodes: int, edges: list[list[int]]) -> bool:
    adj_list = defaultdict(list)
    in_degree = [0] * num_nodes
    
    # 1. Build graph and in-degree array
    for u, v in edges:
        adj_list[u].append(v)
        in_degree[v] += 1
        
    # 2. Add all nodes with 0 incoming edges to the queue
    q = deque([i for i in range(num_nodes) if in_degree[i] == 0])
    
    processed_count = 0
    
    # 3. Process nodes level by level
    while q:
        node = q.popleft()
        processed_count += 1
        
        for neighbor in adj_list[node]:
            in_degree[neighbor] -= 1
            # If the neighbor has no more prerequisites, it's free to process
            if in_degree[neighbor] == 0:
                q.append(neighbor)
                
    # 4. If we couldn't process all nodes, there is a cycle blocking us
    return processed_count != num_nodes

# Example Usage:
# 0 -> 1 -> 2 -> 0 (Cycle)
# 3 -> 4 (No cycle)
edges = [[0, 1], [1, 2], [2, 0], [3, 4]]
print(has_cycle_directed_bfs(5, edges)) # Output: True


# ------------------------------------------------------------------------------
# 5) TOPOLOGICAL SORT (DAG)
# Dependency resolution: Ordering of nodes such that all directed edges go from earlier to later in the order.
# ------------------------------------------------------------------------------
# Iterative option [PREFERRED]
def topo_sort_kahn(adj):
	"""Returns topological order; returns [] if a cycle exists."""

	# 2. Build indegree array
	n = len(adj)
	indegree = [0] * n
	for u in range(n):
		for v in adj[u]:
			indegree[v] += 1

	# 3. Enqueue all nodes with 0 dependencies (indegree 0). These are the starting points.
	q = deque([i for i in range(n) if indegree[i] == 0])

	topological_order = []

	# 4. Explore from nodes in the queue, decrementing indegrees of neighbors.
	while q:
		node = q.popleft()
		topological_order.append(node)
		for neighbor in adj[node]:
			indegree[neighbor] -= 1
			if indegree[neighbor] == 0:
				q.append(neighbor)

	# 5. Check for cycles
    # If we haven't processed all nodes, there's a circular dependency.
	return topological_order if len(topological_order) == n else []


""" Leetcode Problem 210. Course Schedule II.
Given the total number of courses and a list of prerequisite pairs, return the ordering of courses you should take to finish all courses. 
If there are multiple valid orderings, return any of them. If it is impossible to finish all courses, return an empty array.
Input: numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]
"""
def find_order(num_courses, prerequisites):
	adj = [[] for _ in range(num_courses)]
	for u, v in prerequisites:
		adj[v].append(u)  # v is a prerequisite of u

	return topo_sort_kahn(adj)


# ------------------------------------------------------------------------------
# 6) BIPARTITE CHECK (2-COLORING)
# A graph is bipartite if we can color its vertices with 2 colors such that no edge connects same-color vertices.
# ------------------------------------------------------------------------------
# -1 = uncolored
#  0 = first color
#  1 = second color
def is_bipartite(adj):
	n = len(adj)
	color = [-1] * n

	# The outer loop handles disconnected graphs, like 0 --- 1    2 --- 3
	for src in range(n):
		# If a vertex was already colored by a previous BFS, it skips it:
		if color[src] != -1:
			continue
		q = deque([src])
		color[src] = 0

		while q:
			node = q.popleft()
			for neighbor in adj[node]:
				if color[neighbor] == -1:
					color[neighbor] = color[node] ^ 1 # Alternate color (XOR):  0 ^ 1 evaluates to 1, 1 ^ 1 evaluates to 0
					q.append(neighbor)
				# This happens when there is an odd-length cycle, like 0 --- 1 --- 2 --- 0, which cannot be colored with 2 colors:
				elif color[neighbor] == color[node]:
					return False

	return True


# ------------------------------------------------------------------------------
# 7) SHORTEST PATHS
# ------------------------------------------------------------------------------
"""
Unweighted graphs -> BFS -> O(V + E) time and O(V) space.
Weighted graphs with non-negative weights -> Dijkstra's -> O((V + E) log V) time and O(V) space.
Weighted graphs with negative weights -> Bellman-Ford -> O(VE) time and O(V) space.
All-pairs shortest paths -> Floyd-Warshall -> O(V³) time and O(V²) space.
"""

def shortest_path_unweighted(adj, src):
	"""BFS shortest path in unweighted graph. Returns (dist, parent)."""
	n = len(adj)
	dist = [float("inf")] * n
	parent = [-1] * n # For path reconstruction. parent[v] = u means we reached v from u.
	dist[src] = 0

	q = deque([src])
	while q:
		u = q.popleft()
		for v in adj[u]:
			if dist[v] == float("inf"):
				dist[v] = dist[u] + 1
				parent[v] = u
				q.append(v)

	return dist, parent


def reconstruct_path(parent, src, dst):
	"""Reconstruct path using parent array from BFS/Dijkstra/etc."""
	if src == dst:
		return [src]
	
	# If the destination's parent is still -1, the BFS waves never reached it. It's on a disconnected island.
	if parent[dst] == -1:
		return []
	
	path = []
	cur = dst

	# Walk backward from the destination to the source. The source node's parent remains -1, which naturally breaks the loop.
	while cur != -1:
		path.append(cur)
		cur = parent[cur]
	path.reverse()
	return path if path and path[0] == src else []


# Only start to end O((n + m) log n). For all distances from src, see dijkstra() below.
# Time:  O((V + E) log V)
# Space: O(V)
def dijkstra_shortest_path(graph, start, target):
    """
    Returns the shortest distance from start to target.
    Does not reconstruct the path.

    graph format:
    {
        'A': [('B', 4), ('C', 2)],
        'B': [('D', 5)],
        'C': [('B', 1)],
        'D': []
    }
    """

    priority_q = [(0, start)]                # (total_distance_from_start, node)
    shortest_distances = {start: 0}          # only store distances we actually discover

    while priority_q:
        current_dist, node = heapq.heappop(priority_q)

        # Ignore outdated queue entries (Lazy deletion)
        if current_dist > shortest_distances[node]:
            continue

        # Early Exit: If we reached the target, we are done!
        if node == target:
            return current_dist

        for neighbor, weight in graph.get(node, []):
            distance_to_neighbor = current_dist + weight

			# If we found a faster route to the neighbor, update and push it to the priority queue
            if distance_to_neighbor < shortest_distances.get(neighbor, float("inf")):
                shortest_distances[neighbor] = distance_to_neighbor
                heapq.heappush(priority_q, (distance_to_neighbor, neighbor))

    # target is unreachable
    return float("inf")

# All distances from src
# Time:  O((V + E) log V)
# Space: O(V)
def dijkstra(n, edges, src):
	"""
	edges: list of (u, v, w), directed graph. Example: [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)]
	For undirected, add both directions before calling or adjust builder.
	"""
	adj = [[] for _ in range(n)]
	for u, v, w in edges:
		adj[u].append((v, w))

	dist = [float("inf")] * n
	parent = [-1] * n
	dist[src] = 0
	priority_q = [(0, src)]

	while priority_q:
		d, u = heapq.heappop(priority_q)
		if d != dist[u]:
			continue

		for v, w in adj[u]:
			new_d = d + w
			if new_d < dist[v]:
				dist[v] = new_d
				parent[v] = u
				heapq.heappush(priority_q, (new_d, v))

	return dist, parent



# Like Dijkstra but brute force, in order to handle negative edges. Time: O(VE), Space: O(V)
# Useful for:
# - Finding arbitrage (negative weight cycles) like in currency exchange Leetcode 1334
# - "At most K stops", Leetcode 787.
def bellman_ford(num_nodes, edges, src):
	"""
	Handles negative edges and detects reachable negative cycles.
	We are going to loop through all edges V-1 times (since that's the longest path possible), improving the distances to each node.
	If no updates are made in a full pass, we can stop early.
	If we can still improve a distance after the V-th iteration, then a negative cycle exists.
	Returns (dist, parent, has_negative_cycle).
	"""
	dist = [float("inf")] * num_nodes
	parent = [-1] * num_nodes    ## Reconstruction of path
	dist[src] = 0

	for _ in range(num_nodes - 1):
		updated = False    ## Optimization to stop early if no updates are made in a full pass
		for u, v, w in edges:
			# "Relaxation": If we can reach node 'u', AND traveling from 'u' to 'v' 
            # is cheaper than our currently known path to 'v', we update it.
			if dist[u] != float("inf") and dist[u] + w < dist[v]:
				dist[v] = dist[u] + w
				parent[v] = u
				updated = True

		# If we went through every single edge and nothing improved, we are done.
		if not updated:
			break

	# Negative Cycle Verification, if we can still improve a distance after the V-th iteration, then a negative cycle exists.
	for u, v, w in edges:
		if dist[u] != float("inf") and dist[u] + w < dist[v]:
			return dist, parent, True

	return dist, parent, False

# Instead of finding the shortest path from one node A to one node B, it finds the shortest distance between every pair of nodes.
# Time:  O(V³)
# Space: O(V²)
def floyd_warshall(num_nodes, edges):
	"""All-pairs shortest path. Works with negative edges (no negative cycles). """
	INF = float("inf")
	dist = [[INF] * num_nodes for _ in range(num_nodes)] # Adjacency matrix

	# Distance to itself is always zero
	for i in range(num_nodes):
		dist[i][i] = 0

	# Populate initial edges
	for u, v, w in edges:
		dist[u][v] = min(dist[u][v], w) ## min only used in case the problem allows multiple edges between the same nodes

	for k in range(num_nodes):
		for i in range(num_nodes):

			# Optimization: If we can't even reach 'k' from 'i', skip immediately.
			if dist[i][k] == INF:
				continue

			for j in range(num_nodes):

				# Optimization: If we can't reach 'j' from 'k', skip immediately.
				if dist[k][j] == INF:
					continue

				# Relaxation: If the path from 'i' to 'j' through 'k' is shorter than the currently known path from 'i' to 'j', update it.
				if dist[i][k] + dist[k][j] < dist[i][j]:
					dist[i][j] = dist[i][k] + dist[k][j]

	return dist


# ------------------------------------------------------------------------------
# 8) MINIMUM SPANNING TREE
# ------------------------------------------------------------------------------
# How can I connect all nodes together with the minimum total edge cost?
# It is used on a weighted, undirected graph.
# A spanning tree connects all vertices using exactly: V - 1 edges

# Example graph:
#  A --1-- B
#  |       |
#  4       2
#  |       |
#  C --3-- D

# MST:
#  A --1-- B
#          |
#          2
#          |
#  C --3-- D
# ------------------------------------------------------------------------------
# You will need this DSU (Disjoint Set Union) data structure for Kruskal's algorithm, and it's also a common interview topic on its own.
class DSU:
    def __init__(self, n: int):
        # At first, every node is its own parent (its own representative).
        self.parent = [i for i in range(n)]

        # Number of nodes in the component for which this node is the representative (root)
        self.size = [1] * n 

        # Useful in problems to track the number of isolated components
        self.component_count = n

    def find(self, x: int) -> int:
        """
        Finds the (representative) of node x (the root of its component).
        """
        # If x is not its own representative, navigate up the tree to find the representative.
        while x != self.parent[x]:
            # OPTIMIZATION: Path Compression
            # This flattens the tree by making every node on the path point directly to the root representative.
            self.parent[x] = self.parent[self.parent[x]] # Jump directly to grandparent (if ther is not a grandparent, it will point to itself, which is correct)
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        """
        Merges the sets containing x and y.
        Returns False if they were ALREADY in the same set (a cycle!).
        Returns True if they were successfully merged.
        """
        ra = self.find(a)
        rb = self.find(b)

        # They already have the same representative. They are in the same group.
        # If we were adding an edge in a graph, this means we just found a CYCLE!
        if ra == rb:
            return False

        # OPTIMIZATION: Union by Size
        # We want the larger component to become the parent of the smaller component.
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra

        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.component_count -= 1 

        return True

# Used for finding the minimum spanning tree (MST) of a weighted, undirected graph. 
# It connects all vertices with the minimum total edge cost.
def kruskal_mst(num_nodes: int, edges: list[tuple[int, int, int]]) -> tuple[int, list[tuple[int, int, int]]]:
	"""
	edges = [(u, v, w), ...] for undirected graph.
	Returns (mst_weight, mst_edges). If disconnected, mst_edges has < n-1 edges.
	"""
	dsu = DSU(num_nodes)
	mst_weight = 0
	mst_edges = []

	# Sort edges by weight and iterate through them, adding to the MST if they connect two different components.
	for u, v, w in sorted(edges, key=lambda x: x[2]):
		if dsu.union(u, v):
			mst_weight += w
			mst_edges.append((u, v, w))
			# Early exit: If we have already added n-1 edges, we can stop early since a spanning tree of n nodes has exactly n-1 edges.
			if len(mst_edges) == num_nodes - 1:
				break

	return mst_weight, mst_edges


def prim_mst(n, edges):
	"""
	Prim using adjacency list + min-heap.
	Returns MST weight for connected graph, or None if disconnected.
	Alternative to Kruskal's algorithm. Works well for dense graphs.
	"""
	adj = [[] for _ in range(n)]
	for u, v, w in edges:
		adj[u].append((v, w))
		adj[v].append((u, w))

	visited = [False] * n
	min_heap = [(0, 0)]  # (weight, node)
	total = 0
	picked = 0

	while min_heap and picked < n:
		w, u = heapq.heappop(min_heap)
		if visited[u]:
			continue
		visited[u] = True
		total += w
		picked += 1

		for v, w2 in adj[u]:
			if not visited[v]:
				heapq.heappush(min_heap, (w2, v))

	return total if picked == n else None


# ------------------------------------------------------------------------------
# 9) HIGH-YIELD ADVANCED PATTERNS
# ------------------------------------------------------------------------------
# This is a common pattern in "nearest X" grid/graph problems, where you have multiple sources and want the distance to the nearest one. LeetCode 994: Rotting Oranges or LeetCode 286: Walls and Gates are examples.
def multi_source_bfs(n, adj, sources):
	"""
	Distance from nearest source.
	Common in "nearest X" grid/graph interview problems.
	"""
	dist = [float("inf")] * n
	q = deque()
	for s in sources:
		dist[s] = 0
		q.append(s)

	while q:
		u = q.popleft()
		for v in adj[u]:
			if dist[v] == float("inf"):
				dist[v] = dist[u] + 1
				q.append(v)

	return dist

# This is a specialized BFS for graphs with edge weights of only 0 or 1. It uses a deque to achieve O(V + E) time, which is faster than Dijkstra's O((V + E) log V) for this specific case.
# The optimization is that when we traverse a 0-weight edge, we add the neighbor to the front of the deque (since it doesn't increase distance), and when we traverse a 1-weight edge, we add it to the back (since it increases distance by 1).
def zero_one_bfs(n, edges, src):
	"""
	edges = [(u, v, w)] where w in {0, 1}.
	Faster than Dijkstra for 0/1 weighted graphs.
	"""
	adj = [[] for _ in range(n)]
	for u, v, w in edges:
		adj[u].append((v, w))

	INF = float("inf")
	dist = [INF] * n
	dist[src] = 0
	dq = deque([src])

	while dq:
		u = dq.popleft()
		for v, w in adj[u]:
			nd = dist[u] + w
			if nd < dist[v]:
				dist[v] = nd
				if w == 0:
					dq.appendleft(v)
				else:
					dq.append(v)

	return dist


# ------------------------------------------------------------------------------
# 10) GRID AS GRAPH (VERY COMMON IN INTERVIEWS)
# ------------------------------------------------------------------------------
def shortest_path_grid(grid, start, target):
    """
    Finds the minimum steps from start to target in a 2D grid using BFS.
    grid values: 0 = blocked, 1 = walkable
    Returns minimum steps, or -1 if unreachable.
    """
    # Standardize grid validation
    if not grid or not grid[0]:
        return -1

    rows, cols = len(grid), len(grid[0])
    start_row, start_col = start
    target_row, target_col = target

    # Early exit for blocked start/target
    if grid[start_row][start_col] == 0 or grid[target_row][target_col] == 0:
        return -1

    # Abstracting the Neighbor Generator into a separate function, preventing deep nesting
    def get_walkable_neighbors(row, col):
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # Up, Down, Left, Right
        
        for row_offset, col_offset in directions:
            next_row, next_col = row + row_offset, col + col_offset
            
            # Yield the neighbor only if it is inside the grid and walkable
            if 0 <= next_row < rows and 0 <= next_col < cols and grid[next_row][next_col] == 1:
                yield (next_row, next_col) ## Yield turns the function into a Generator (Lazy Evaluation), streaming neighbors one at a time instead of building a full list in memory.
	
    queue = deque([(start_row, start_col, 0)]) # (row, col, steps_taken)
    visited = {(start_row, start_col)} # We use a set for 'visited', could also use a boolean matrix. 

    while queue:
        current_row, current_col, steps = queue.popleft()

        # Check if we reached the finish line
        if (current_row, current_col) == (target_row, target_col):
            return steps

        # Expand the frontier
        for next_row, next_col in get_walkable_neighbors(current_row, current_col):
            if (next_row, next_col) not in visited:
                visited.add((next_row, next_col)) # CRITICAL: Mark as visited BEFORE appending to the queue to prevent duplicate nodes from flooding the queue.
                queue.append((next_row, next_col, steps + 1))

    return -1


# ------------------------------------------------------------------------------
# 11) INTERVIEW CHECKLIST + PITFALLS
# ------------------------------------------------------------------------------
"""
Interview checklist before coding:
1) Is graph directed or undirected?
2) Is it weighted? Any negative weights?
3) Need one path, shortest path, all paths, or ordering?
4) Could graph be disconnected?
5) Node labels integer or arbitrary strings?
6) Need to return path itself or just cost/boolean?

Common pitfalls:
- Forgetting to mark visited at enqueue-time in BFS, causing duplicates.
- Using Dijkstra on negative-weight edges.
- Missing disconnected components (only starting from node 0).
- Mixing up indegree for directed vs undirected graphs.
- For topological sort, forgetting cycle detection.
- In DFS cycle detection (undirected), not tracking parent.
"""


if __name__ == "__main__":
	# Basic undirected graph
	n1 = 6
	edges1 = [(0, 1), (0, 2), (1, 3), (2, 4), (4, 5)]
	adj1 = build_adj_list(n1, edges1, directed=False)

	print("BFS:", bfs_traversal(adj1, 0))
	print("DFS iterative:", dfs_iterative(adj1, 0))
	print("Connected components:", connected_components(adj1))
	print("Bipartite:", is_bipartite(adj1))

	dist, parent = shortest_path_unweighted(adj1, 0)
	print("Unweighted dist:", dist)
	print("Path 0->5:", reconstruct_path(parent, 0, 5))

	# Directed acyclic graph for topo sort
	n2 = 6
	dag_edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
	dag_adj = build_adj_list(n2, dag_edges, directed=True)
	print("Topo Kahn:", topo_sort_kahn(dag_adj))
	print("Topo DFS:", topo_sort_dfs(dag_adj))

	# Weighted shortest path
	n3 = 5
	weighted_edges = [
		(0, 1, 4),
		(0, 2, 1),
		(2, 1, 2),
		(1, 3, 1),
		(2, 3, 5),
		(3, 4, 3),
	]
	d_dist, d_parent = dijkstra(n3, weighted_edges, 0)
	print("Dijkstra dist:", d_dist)
	print("Path 0->4:", reconstruct_path(d_parent, 0, 4))

	# Bellman-Ford with a negative edge (no negative cycle)
	bf_edges = [
		(0, 1, 1),
		(1, 2, -1),
		(2, 3, -1),
		(0, 3, 4),
	]
	bf_dist, _, neg = bellman_ford(4, bf_edges, 0)
	print("Bellman-Ford dist:", bf_dist, "negative_cycle:", neg)

	# MST
	n4 = 4
	mst_edges = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
	print("Kruskal MST:", kruskal_mst(n4, mst_edges))
	print("Prim MST weight:", prim_mst(n4, mst_edges))

	# Grid shortest path
	grid = [
		[1, 1, 0, 1],
		[0, 1, 1, 1],
		[0, 0, 1, 0],
		[1, 1, 1, 1],
	]
	print("Grid shortest path:", shortest_path_grid(grid, (0, 0), (3, 3)))
