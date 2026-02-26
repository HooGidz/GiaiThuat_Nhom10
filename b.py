"""
Cài đặt Cây B (B-Tree).

Thuộc tính:
- t: bậc tối thiểu (minimum degree)
- Mỗi node có tối đa 2t - 1 khóa
- Mỗi node (không phải root) có tối thiểu t - 1 khóa
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class BTreeNode:
    t: int
    leaf: bool
    keys: List[int] = field(default_factory=list)
    children: List["BTreeNode"] = field(default_factory=list)

    def traverse(self) -> List[int]:
        """Duyệt cây theo thứ tự tăng dần."""
        result: List[int] = []
        for i in range(len(self.keys)):
            if not self.leaf:
                result.extend(self.children[i].traverse())
            result.append(self.keys[i])
        if not self.leaf:
            result.extend(self.children[len(self.keys)].traverse())
        return result

    def search(self, key: int) -> Optional["BTreeNode"]:
        """Tìm kiếm khóa trong cây."""
        i = 0
        while i < len(self.keys) and key > self.keys[i]:
            i += 1

        if i < len(self.keys) and self.keys[i] == key:
            return self

        if self.leaf:
            return None

        return self.children[i].search(key)


class BTree:
    def __init__(self, t: int):
        if t < 2:
            raise ValueError("B-Tree phải có bậc tối thiểu >= 2")
        self.t = t
        self.root = BTreeNode(t, True)

    def insert(self, key: int) -> None:
        """Chèn khóa vào cây."""
        root = self.root
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(self.t, False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
            self._insert_non_full(new_root, key)
        else:
            self._insert_non_full(root, key)

    def _insert_non_full(self, node: BTreeNode, key: int) -> None:
        i = len(node.keys) - 1

        if node.leaf:
            node.keys.append(0)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1

            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent: BTreeNode, index: int) -> None:
        """Tách node khi đầy."""
        t = self.t
        full_child = parent.children[index]
        new_child = BTreeNode(t, full_child.leaf)

        parent.keys.insert(index, full_child.keys[t - 1])
        parent.children.insert(index + 1, new_child)

        new_child.keys = full_child.keys[t:]
        full_child.keys = full_child.keys[: t - 1]

        if not full_child.leaf:
            new_child.children = full_child.children[t:]
            full_child.children = full_child.children[:t]

    def traverse(self) -> List[int]:
        return self.root.traverse()

    def search(self, key: int) -> bool:
        return self.root.search(key) is not None


# ======================
# PHẦN DEMO
# ======================
if __name__ == "__main__":
    btree = BTree(t=3)  # bậc tối thiểu = 3

    values = [10, 20, 5, 6, 12, 30, 7, 17]

    print("=== CHÈN CÁC PHẦN TỬ ===")
    for v in values:
        btree.insert(v)
        print(f"Đã chèn {v}")

    print("\nDuyệt cây (tăng dần):")
    print(btree.traverse())

    print("\n=== TÌM KIẾM ===")
    print("Tìm 6:", btree.search(6))
    print("Tìm 15:", btree.search(15))