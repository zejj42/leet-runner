# 721. Accounts Merge

<span class="badge medium">Medium</span> <span class="where">graph · First 75 · V · Finding Rhythm</span>

<https://leetcode.com/problems/accounts-merge/>
Each entry of `accounts` is a list of strings: a person's name, followed by one or more email addresses of that account.

Accounts that have an email in common belong to one person, and this carries on: if the first shares an email with the second and the second with a third, all three are one. A shared name alone proves nothing, since different people can have the same name. All accounts of one person do carry the same name.

Return one list per person: the name first, then every email of that person, each once, **in sorted order**. The lists may come in any order.

**Example 1:**

> **Input:** `accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]`  
> **Output:** `[["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]`  
> **Explanation:** The first two accounts share `"johnsmith@mail.com"`; the other two share nothing with anyone.  

**Example 2:**

> **Input:** `accounts = [["Gabe","Gabe0@m.co","Gabe3@m.co","Gabe1@m.co"],["Kevin","Kevin3@m.co","Kevin5@m.co","Kevin0@m.co"],["Ethan","Ethan5@m.co","Ethan4@m.co","Ethan0@m.co"],["Hanzo","Hanzo3@m.co","Hanzo1@m.co","Hanzo0@m.co"],["Fern","Fern5@m.co","Fern1@m.co","Fern0@m.co"]]`  
> **Output:** `[["Ethan","Ethan0@m.co","Ethan4@m.co","Ethan5@m.co"],["Gabe","Gabe0@m.co","Gabe1@m.co","Gabe3@m.co"],["Hanzo","Hanzo0@m.co","Hanzo1@m.co","Hanzo3@m.co"],["Kevin","Kevin0@m.co","Kevin3@m.co","Kevin5@m.co"],["Fern","Fern0@m.co","Fern1@m.co","Fern5@m.co"]]`  

**Constraints:**

 - `1 <= accounts.length <= 1000`
 - `2 <= accounts[i].length <= 10`
 - `1 <= accounts[i][j].length <= 30`
 - `accounts[i][0]` consists of English letters.
 - `accounts[i][j] (for j > 0)` is a valid email.
