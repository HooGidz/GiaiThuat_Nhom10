"""
Cài đặt Cây Đỏ-Đen (Red-Black Tree).

Thuộc tính:
1. Mỗi node có màu ĐỎ hoặc ĐEN
2. Gốc luôn màu ĐEN
3. Không có 2 node ĐỎ liên tiếp
4. Mọi đường từ node đến NIL có cùng số node ĐEN
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List


RED = True
BLACK = False


@dataclass
class RBNode:
    key: int
    color: bool = RED
    left: Optional["RBNode"] = None
    right: Optional["RBNode"] = None
    parent: Optional["RBNode"] = None


class RedBlackTree:

    def __init__(self):
        self.NIL = RBNode(key=0, color=BLACK)
        self.root: RBNode = self.NIL

    def insert(self, key: int) -> None:
        new_node = RBNode(key=key, left=self.NIL, right=self.NIL)

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent

        if parent is None:
            self.root = new_node
        elif key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        new_node.color = RED
        self._fix_insert(new_node)

    def _fix_insert(self, node: RBNode) -> None:
        while node != self.root and node.parent.color == RED:
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right

                if uncle.color == RED:
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    node.parent.parent.color = RED
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self._left_rotate(node)

                    node.parent.color = BLACK
                    node.parent.parent.color = RED
                    self._right_rotate(node.parent.parent)
            else:
                uncle = node.parent.parent.left

                if uncle.color == RED:
                    node.parent.color = BLACK
                    uncle.color = BLACK
                    node.parent.parent.color = RED
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self._right_rotate(node)

                    node.parent.color = BLACK
                    node.parent.parent.color = RED
                    self._left_rotate(node.parent.parent)

        self.root.color = BLACK

    def _left_rotate(self, x: RBNode) -> None:
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def _right_rotate(self, y: RBNode) -> None:
        x = y.left
        y.left = x.right

        if x.right != self.NIL:
            x.right.parent = y

        x.parent = y.parent

        if y.parent is None:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x

        x.right = y
        y.parent = x

    def search(self, key: int) -> bool:
        current = self.root
        while current != self.NIL:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return False

    def inorder(self) -> List[int]:
        return self._inorder_helper(self.root)

    def _inorder_helper(self, node: RBNode) -> List[int]:
        if node == self.NIL:
            return []
        return (
            self._inorder_helper(node.left)
            + [node.key]
            + self._inorder_helper(node.right)
        )


if __name__ == "__main__":
    rb = RedBlackTree()

    values = [10, 20, 30, 15, 25, 5]

    print("=== CHÈN ===")
    for v in values:
        rb.insert(v)
        print(f"Đã chèn {v}")

    print("\nDuyệt inorder:")
    print(rb.inorder())

    print("\n=== TÌM KIẾM ===")
    print("Tìm 15:", rb.search(15))
    print("Tìm 99:", rb.search(99))