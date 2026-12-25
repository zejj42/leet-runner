# 310. Minimum Height Trees

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/minimum-height-trees/>

You get a tree with `n` nodes numbered `0` to `n - 1`: a connected, undirected graph without cycles. Its `n - 1` edges are listed in `edges`, where `[a, b]` joins nodes `a` and `b`.

Any node can be picked as the root. The height of the rooted tree is then the number of edges on the longest path going down from the root to a leaf.

Return every node that gives the smallest possible height when picked as the root, in any order.

**Example 1:**

> **Input:** `n = 4, edges = [[1,0],[1,2],[1,3]]`  
> **Output:** `[1]`  
> **Explanation:** Rooted at node 1 the height is 1, and every other root gives 2.  

**Example 2:**

> **Input:** `n = 6, edges = [[3,0],[3,1],[3,2],[3,4],[5,4]]`  
> **Output:** `[3,4]`  
> **Explanation:** Rooted at node 3 or node 4 the height is 2, the smallest there is.  

**Constraints:**

 - `1 <= n <= 2 * 10^4`
 - `edges.length == n - 1`
 - `0 <= a_i, b_i < n`
 - `a_i != b_i`
 - All pairs `(a_i, b_i)` are different.
 - The input is always a tree, with no edge listed twice.
