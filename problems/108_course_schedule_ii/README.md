# 210. Course Schedule II

<span class="badge medium">Medium</span> <span class="where">graph · Beyond 75 · XII · Building Higher</span>

<https://leetcode.com/problems/course-schedule-ii/>

There are `numCourses` courses, numbered `0` to `numCourses - 1`. A pair `[a, b]` in `prerequisites` means course `b` has to be taken before course `a`.

Return an order in which all the courses can be taken. Any valid order is accepted. If no such order exists, return an empty list.

**Example 1:**

> **Input:** `numCourses = 2, prerequisites = [[1,0]]`  
> **Output:** `[0,1]`  
> **Explanation:** Course 0 has to come before course 1.  

**Example 2:**

> **Input:** `numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]`  
> **Output:** `[0,2,1,3]`  
> **Explanation:** `[0,1,2,3]` is accepted too.  

**Example 3:**

> **Input:** `numCourses = 1, prerequisites = []`  
> **Output:** `[0]`  

**Constraints:**

 - `1 <= numCourses <= 2000`
 - `0 <= prerequisites.length <= numCourses * (numCourses - 1)`
 - `prerequisites[i].length == 2`
 - `0 <= a_i, b_i < numCourses`
 - `a_i != b_i`
 - All the pairs `[a_i, b_i]` are **distinct**.
