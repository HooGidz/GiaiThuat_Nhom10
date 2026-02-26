"""
Cài đặt Cây AVL (AVL Tree).

Chức năng:
- Chèn
- Xóa
- Tìm kiếm
- Duyệt cây
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List


@dataclass
class AVLNode:
    key: int
    left: Optional["AVLNode"] = None
    right: Optional["AVLNode"] = None
    height: int = 1


class AVLTree:

    def insert(self, root: Optional[AVLNode], key: int) -> AVLNode:
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = 1 + max(self._height(root.left), self._height(root.right))
        balance = self._get_balance(root)

        if balance > 1 and key < root.left.key:
            return self._right_rotate(root)

        if balance < -1 and key > root.right.key:
            return self._left_rotate(root)

        if balance > 1 and key > root.left.key:
            root.left = self._left_rotate(root.left)
            return self._right_rotate(root)

        if balance < -1 and key < root.right.key:
            root.right = self._right_rotate(root.right)
            return self._left_rotate(root)

        return root

    def delete(self, root: Optional[AVLNode], key: int) -> Optional[AVLNode]:
        if not root:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            temp = self._min_value_node(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)

        root.height = 1 + max(self._height(root.left), self._height(root.right))
        balance = self._get_balance(root)

        if balance > 1 and self._get_balance(root.left) >= 0:
            return self._right_rotate(root)

        if balance > 1 and self._get_balance(root.left) < 0:
            root.left = self._left_rotate(root.left)
            return self._right_rotate(root)

        if balance < -1 and self._get_balance(root.right) <= 0:
            return self._left_rotate(root)

        if balance < -1 and self._get_balance(root.right) > 0:
            root.right = self._right_rotate(root.right)
            return self._left_rotate(root)

        return root

    def search(self, root: Optional[AVLNode], key: int) -> bool:
        if not root:
            return False
        if key == root.key:
            return True
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)

    def inorder(self, root: Optional[AVLNode]) -> List[int]:
        if not root:
            return []
        return self.inorder(root.left) + [root.key] + self.inorder(root.right)

    def _left_rotate(self, z: AVLNode) -> AVLNode:
        y = z.right
        t2 = y.left
        y.left = z
        z.right = t2
        z.height = 1 + max(self._height(z.left), self._height(z.right))
        y.height = 1 + max(self._height(y.left), self._height(y.right))
        return y

    def _right_rotate(self, z: AVLNode) -> AVLNode:
        y = z.left
        t3 = y.right
        y.right = z
        z.left = t3
        z.height = 1 + max(self._height(z.left), self._height(z.right))
        y.height = 1 + max(self._height(y.left), self._height(y.right))
        return y

    def _height(self, node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    def _get_balance(self, node: Optional[AVLNode]) -> int:
        return self._height(node.left) - self._height(node.right) if node else 0

    def _min_value_node(self, node: AVLNode) -> AVLNode:
        current = node
        while current.left:
            current = current.left
        return current



if __name__ == "__main__":
    avl = AVLTree()
    root = None

    values = [10, 20, 30, 40, 50, 25]

    print("=== CHÈN CÁC PHẦN TỬ ===")
    for value in values:
        root = avl.insert(root, value)
        print(f"Đã chèn {value}")

    print("\nDuyệt Inorder (tăng dần):")
    print(avl.inorder(root))

    print("\n=== TÌM KIẾM ===")
    print("Tìm 25:", avl.search(root, 25))
    print("Tìm 99:", avl.search(root, 99))

    print("\n=== XÓA 40 ===")
    root = avl.delete(root, 40)
    print("Inorder sau khi xóa 40:")
    print(avl.inorder(root))