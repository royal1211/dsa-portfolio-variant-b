"""İkili axtarış ağacı (BST) və Qraf (BFS/DFS) modulu (AI ilə hazırlanmış tədris modulu)."""

from collections import deque


class BSTNode:
    # İkili axtarış ağacının tək düyününü saxlayır.
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    # Sadə İkili Axtarış Ağacı (BST) strukturu.
    def __init__(self):
        self.root = None

    def insert(self, key):
        # Ağaca yeni açar əlavə edir; orta O(log n), ən pis O(n).
        if self.root is None:
            self.root = BSTNode(key)
            return
        cur = self.root
        while True:
            if key < cur.key:
                if cur.left is None:
                    cur.left = BSTNode(key)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = BSTNode(key)
                    return
                cur = cur.right

    def search(self, key):
        # Verilmiş açarın ağacda olub-olmadığını yoxlayır; orta O(log n), ən pis O(n).
        cur = self.root
        while cur is not None:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False

    def inorder(self):
        # Ağacı sol-kök-sağ sırası ilə (artan sırada) gəzir; vaxt O(n).
        result = []

        def _visit(node):
            if node is None:
                return
            _visit(node.left)
            result.append(node.key)
            _visit(node.right)

        _visit(self.root)
        return result


class Graph:
    # Qonşuluq siyahısı (adjacency list) əsaslı qraf strukturu.
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, directed=False):
        # İki təpə arasında til əlavə edir; vaxt O(1).
        self.adj.setdefault(u, []).append(v)
        self.adj.setdefault(v, [])
        if not directed:
            self.adj[v].append(u)

    def bfs(self, start):
        # Eninə axtarış (BFS) ilə təpələri gəzir; vaxt O(V + E).
        if start not in self.adj:
            return []
        visited = {start}
        q = deque([start])
        order = []
        while q:
            node = q.popleft()
            order.append(node)
            for nb in self.adj[node]:
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)
        return order

    def dfs(self, start):
        # Dərinə axtarış (DFS) ilə təpələri gəzir; vaxt O(V + E).
        if start not in self.adj:
            return []
        visited = set()
        order = []

        def _dfs(node):
            visited.add(node)
            order.append(node)
            for nb in self.adj[node]:
                if nb not in visited:
                    _dfs(nb)

        _dfs(start)
        return order


if __name__ == "__main__":
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(val)
    print("BST Inorder:", bst.inorder())
    print("BST Axtarış (40):", bst.search(40))
    print("BST Axtarış (99):", bst.search(99))

    g = Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "E")
    print("Qraf BFS (A):", g.bfs("A"))
    print("Qraf DFS (A):", g.dfs("A"))
