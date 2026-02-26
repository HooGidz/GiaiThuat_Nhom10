"""
Cài đặt Cây 2-3-4 (B-Tree với t = 2).

Thuộc tính:
- Mỗi node có tối đa 3 khóa
- Tối đa 4 con
- Tự động tách (split) khi node đầy
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Node234:
    leaf: bool
    keys: List[int] = field(default_factory=list)
    children: List["Node234"] = field(default_factory=list)

    def traverse(self) -> List[int]:
        """Duyệt inorder."""
        result: List[int] = []
        for i in range(len(self.keys)):
            if not self.leaf:
                result.extend(self.children[i].traverse())
            result.append(self.keys[i])
        if not self.leaf:
            result.extend(self.children[len(self.keys)].traverse())
        return result

    def search(self, key: int) -> Optional["Node234"]:
        """Tìm kiếm khóa."""
        i = 0
        while i < len(self.keys) and key > self.keys[i]:
            i += 1

        if i < len(self.keys) and self.keys[i] == key:
            return self

        if self.leaf:
            return None

        return self.children[i].search(key)


class Tree234:
    """
    Cây 2-3-4.
    Thực chất là B-Tree với minimum degree t = 2.
    """

    def __init__(self):
        self.root = Node234(leaf=True)

    def insert(self, key: int) -> None:
        """Chèn khóa vào cây."""
        root = self.root

        if len(root.keys) == 3:
            new_root = Node234(leaf=False, children=[root])
            self._split_child(new_root, 0)
            self.root = new_root
            self._insert_non_full(new_root, key)
        else:
            self._insert_non_full(root, key)

    def _insert_non_full(self, node: Node234, key: int) -> None:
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

            if len(node.children[i].keys) == 3:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1

            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent: Node234, index: int) -> None:
        """
        Tách node có 3 khóa thành 2 node.
        Đưa khóa giữa lên cha.
        """
        full_child = parent.children[index]
        new_child = Node234(leaf=full_child.leaf)

        # Đưa khóa giữa lên cha
        parent.keys.insert(index, full_child.keys[1])
        parent.children.insert(index + 1, new_child)

        # Chia khóa
        new_child.keys = [full_child.keys[2]]
        full_child.keys = [full_child.keys[0]]

        # Nếu không phải lá thì chia children
        if not full_child.leaf:
            new_child.children = full_child.children[2:]
            full_child.children = full_child.children[:2]

    def search(self, key: int) -> bool:
        return self.root.search(key) is not None

    def traverse(self) -> List[int]:
        return self.root.traverse()


# ======================
# PHẦN DEMO
# ======================
if __name__ == "__main__":
    tree = Tree234()

    values = [10, 20, 30, 40, 50, 60, 70, 80]

    print("=== CHÈN CÁC PHẦN TỬ ===")
    for v in values:
        tree.insert(v)
        print(f"Đã chèn {v}")

    print("\nDuyệt cây (inorder):")
    print(tree.traverse())

    print("\n=== TÌM KIẾM ===")
    print("Tìm 40:", tree.search(40))
    print("Tìm 99:", tree.search(99))