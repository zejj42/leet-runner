# 133. Clone Graph

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · III · Stepping Up</span>

<https://leetcode.com/problems/clone-graph/>

You get a `node` of an undirected graph in which every node can be reached from every other. Build a **deep copy** of the whole graph and return the copy of `node`.

A `Node` has a number, `val`, and a list of the nodes it is joined to, `neighbors`. The copy has the same numbers and the same connections, in the same order, and is made of new nodes only: none of them is, or leads to, a node of the original.

The examples write a graph as a list with one entry per node, starting with node `1`: the numbers of its neighbours. `node` is always node `1`, or `None` when the graph is empty.

**Example 1:**

> **Input:** `node = [[2,4],[1,3],[2,4],[1,3]]`  
> **Output:** `[[2,4],[1,3],[2,4],[1,3]]`  
> **Explanation:** Four nodes in a ring: 1 is joined to 2 and 4, 2 to 1 and 3, and so on.  

**Example 2:**

> **Input:** `node = [[]]`  
> **Output:** `[[]]`  
> **Explanation:** A single node, joined to nothing.  

**Example 3:**

> **Input:** `node = []`  
> **Output:** `[]`  
> **Explanation:** No nodes at all.  

**Constraints:**

 - The graph has between `0` and `100` nodes.
 - `1 <= Node.val <= 100`, a different number for each node.
 - No node is joined to itself, and no two nodes are joined twice.
 - Every node can be reached from `node`.
