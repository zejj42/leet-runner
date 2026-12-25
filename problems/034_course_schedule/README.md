# 207. Course Schedule

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · IV · Building Blocks</span>

<https://leetcode.com/problems/course-schedule/>

There are `numCourses` courses, numbered from `0` to `numCourses - 1`, and you want to take all of them. Each entry `[a, b]` of `prerequisites` means that course `b` has to be finished before you may start course `a`.

Return `true` if there is an order in which every course can be taken, and `false` if there is none.

**Example 1:**

> **Input:** `numCourses = 2, prerequisites = [[1,0]]`  
> **Output:** `true`  
> **Explanation:** Take course 0 first, then course 1.  

**Example 2:**

> **Input:** `numCourses = 2, prerequisites = [[1,0],[0,1]]`  
> **Output:** `false`  
> **Explanation:** Each of the two courses has to come before the other.  

**Constraints:**

 - `1 <= numCourses <= 2000`
 - `0 <= prerequisites.length <= 5000`
 - `prerequisites[i].length == 2`
 - `0 <= a_i, b_i < numCourses`
 - No pair appears twice in `prerequisites`.
