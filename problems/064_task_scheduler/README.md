# 621. Task Scheduler

<span class="badge medium">Medium</span> <span class="where">heap · First 75 · VII · Rounding Out</span>

<https://leetcode.com/problems/task-scheduler/>
You get a list of jobs, `tasks`, each marked with a capital letter, and a number `n`. Time passes in equal slots. In one slot the processor either runs one job or stays idle.

The jobs can be run in any order, but two jobs with the same letter need **at least** `n` slots between them.

Return the **smallest** number of slots in which all the jobs can be run.

**Example 1:**

> **Input:** `tasks = ["A","A","A","B","B","B"], n = 2`  
> **Output:** `8`  
> **Explanation:** Eight slots are enough, with two of them left idle.  

**Example 2:**

> **Input:** `tasks = ["A","C","A","B","D","B"], n = 1`  
> **Output:** `6`  
> **Explanation:** A slot is never wasted here, so six jobs take six slots.  

**Example 3:**

> **Input:** `tasks = ["A","A","A","B","B","B"], n = 3`  
> **Output:** `10`  
> **Explanation:** The longer wait leaves four slots idle.  

**Constraints:**

 - `1 <= tasks.length <= 10^4`
 - `tasks[i]` is an uppercase English letter.
 - `0 <= n <= 100`
