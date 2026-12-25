"""588. Design In-Memory File System  (Hard)
https://leetcode.com/problems/design-in-memory-file-system/

Press ▶ to judge this file.
"""

class FileSystem:

    def __init__(self):
        raise NotImplementedError  # your code goes here

    def ls(self, path: str) -> list[str]:
        raise NotImplementedError  # your code goes here

    def mkdir(self, path: str) -> None:
        raise NotImplementedError  # your code goes here

    def addContentToFile(self, filePath: str, content: str) -> None:
        raise NotImplementedError  # your code goes here

    def readContentFromFile(self, filePath: str) -> str:
        raise NotImplementedError  # your code goes here
