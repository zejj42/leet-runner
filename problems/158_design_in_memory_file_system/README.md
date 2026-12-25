# 588. Design In-Memory File System

<span class="badge hard">Hard</span> <span class="where">trie · Beyond 75 · XVIII · Heavy Lifting</span>

<https://leetcode.com/problems/design-in-memory-file-system/>

Build a `FileSystem` that keeps directories and files in memory.

 - `FileSystem()` creates one that holds only the root directory, `/`.
 - `List<String> ls(String path)` lists what is at `path`. For a directory, that is the names of all files and directories directly inside it, in **alphabetical order**. For a file, it is a list with only that file's own name.
 - `void mkdir(String path)` creates the directory `path`, together with every directory on the way that does not exist yet.
 - `void addContentToFile(String filePath, String content)` creates the file with `content` in it. If the file exists already, `content` is added at its end.
 - `String readContentFromFile(String filePath)` returns everything in the file.

**Example 1:**

> **Calls:** `["FileSystem", "ls", "mkdir", "addContentToFile", "ls", "readContentFromFile"]`  
> **Arguments:** `[[], ["/"], ["/a/b/c"], ["/a/b/c/d", "hello"], ["/"], ["/a/b/c/d"]]`  
> **Output:** `[null, [], null, null, ["a"], "hello"]`  
> **Explanation:** The root is empty at first. Later it holds `a`, the first directory on the way to `c`.  

**Constraints:**

 - `1 <= path.length, filePath.length <= 100`
 - Every path starts with `/` and does not end with `/`, except for the root itself, which is just `/`.
 - Names of files and directories are made of lowercase English letters, and no two things in one directory share a name.
 - `1 <= content.length <= 50`
 - Every call makes sense: nothing is listed or read that does not exist, and a file is only created in a directory that exists.
 - At most `300` calls are made.
