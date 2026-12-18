"""İkili axtarış ağacı (BST) və Qraf (BFS/DFS) üçün portfolio skeleti."""

from collections import deque
from typing import Any, Optional


class BSTNode:
    """BST düyünü."""

    def __init__(self, key: Any) -> None:
        self.key = key
        self.left: Optional["BSTNode"] = None
        self.right: Optional["BSTNode"] = None


class BinarySearchTree:
    """Sadə İkili Axtarış Ağacı skeleti."""

    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None

    def insert(self, key: Any) -> None:
        """Ağaca yeni açar əlavə edir."""
        if self.root is None:
            self.root = BSTNode(key)
            return
        curr = self.root
        while True:
            if key < curr.key:
                if curr.left is None:
                    curr.left = BSTNode(key)
                    return
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = BSTNode(key)
                    return
                curr = curr.right

    def contains(self, key: Any) -> bool:
        """Açarın ağacda olub-olmadığını yoxlayır."""
        curr = self.root
        while curr is not None:
            if key == curr.key:
                return True
            curr = curr.left if key < curr.key else curr.right
        return False


class Graph:
    """Qonşuluq siyahısı (Adjacency List) əsaslı qraf skeleti."""

    def __init__(self) -> None:
        self.adj: dict[Any, list[Any]] = {}

    def add_edge(self, u: Any, v: Any, directed: bool = False) -> None:
        self.adj.setdefault(u, []).append(v)
        self.adj.setdefault(v, [])
        if not directed:
            self.adj[v].append(u)

    def bfs(self, start: Any) -> list[Any]:
        """Eninə axtarış (BFS): O(V + E)."""
        if start not in self.adj:
            return []
        visited = {start}
        queue = deque([start])
        order: list[Any] = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbor in self.adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order

    def dfs(self, start: Any) -> list[Any]:
        """Dərinə axtarış (DFS, iterativ): O(V + E)."""
        if start not in self.adj:
            return []
        visited: set[Any] = set()
        stack: list[Any] = [start]
        order: list[Any] = []
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            order.append(node)
            for neighbor in reversed(self.adj[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
        return order
