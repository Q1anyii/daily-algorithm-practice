"""
题目：226. 翻转二叉树 (invertTree)
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==================== 题目描述 ====================
"""
给你一棵二叉树的根节点 root，翻转这棵二叉树，并返回其根节点。

示例 1：
输入：root = [4,2,7,1,3,6,9]
输出：[4,7,2,9,6,3,1]

示例 2：
输入：root = [2,1,3]
输出：[2,3,1]

示例 3：
输入：root = []
输出：[]

提示：
树中节点数目范围在 [0, 100] 内
-100 <= Node.val <= 100
"""


# ==================== 代码实现 ====================
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: return root
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root


# ==================== 测试用例 ====================
def build(vals):
    """按层序（LeetCode 风格，None 表示空位）建树"""
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue = [root]
    i = 1
    while i < len(vals):
        node = queue.pop(0)
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


def to_level(node):
    """层序序列化，保留 None 占位，末尾 None 去掉"""
    if not node:
        return []
    out, queue = [], [node]
    while queue:
        n = queue.pop(0)
        if n is None:
            out.append(None)
            continue
        out.append(n.val)
        queue.append(n.left)
        queue.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


def test_solution():
    sol = Solution()

    # 示例 1
    assert to_level(sol.invertTree(build([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    # 示例 2
    assert to_level(sol.invertTree(build([2, 1, 3]))) == [2, 3, 1]

    # 边界：空树
    assert sol.invertTree(None) is None
    assert to_level(sol.invertTree(None)) == []

    # 边界：单节点
    assert to_level(sol.invertTree(build([1]))) == [1]
    assert to_level(sol.invertTree(build([0]))) == [0]

    # 左斜树 → 右斜树
    assert to_level(sol.invertTree(build([1, 2, None, 3]))) == [1, None, 2, None, 3]
    # 右斜树 → 左斜树
    assert to_level(sol.invertTree(build([1, None, 2, None, 3]))) == [1, 2, None, 3]

    # 只有单侧子节点
    assert to_level(sol.invertTree(build([1, 2]))) == [1, None, 2]
    assert to_level(sol.invertTree(build([1, None, 2]))) == [1, 2]

    # 值重复，验证按位置翻转而不按值
    assert to_level(sol.invertTree(build([2, 2, 2]))) == [2, 2, 2]

    # 负数
    assert to_level(sol.invertTree(build([-1, -2, -3]))) == [-1, -3, -2]

    # 翻转两次回到原样
    t = build([4, 2, 7, 1, 3, 6, 9])
    back = sol.invertTree(sol.invertTree(t))
    assert to_level(back) == [4, 2, 7, 1, 3, 6, 9]

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
