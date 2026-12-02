"""
题目：94. 二叉树的中序遍历 (inorderTraversal)
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==================== 题目描述 ====================
"""
给定一个二叉树的根节点 root，返回它的中序遍历。

示例 1：
输入：root = [1,null,2,3]
输出：[1,3,2]

示例 2：
输入：root = []
输出：[]

提示：
树中节点数目在范围 [0, 100] 内
-100 <= Node.val <= 100
"""


# ==================== 代码实现 ====================
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()
    # 示例：1 只有右子树，2 只有左子树
    n3 = TreeNode(3)
    n2 = TreeNode(2, n3, None)
    n1 = TreeNode(1, None, n2)
    assert sol.inorderTraversal(n1) == [1, 3, 2]

    # 边界：空树
    assert sol.inorderTraversal(None) == []

    # 边界：单节点
    assert sol.inorderTraversal(TreeNode(1)) == [1]

    # 左斜树：1 <- 2 <- 3，最深的左孩子最先出，中序是 3,2,1
    l3 = TreeNode(3)
    l2 = TreeNode(2, l3)
    l1 = TreeNode(1, l2)
    assert sol.inorderTraversal(l1) == [3, 2, 1]

    # 右斜树
    r3 = TreeNode(3)
    r2 = TreeNode(2, None, r3)
    r1 = TreeNode(1, None, r2)
    assert sol.inorderTraversal(r1) == [1, 2, 3]

    # 满二叉树：中序应严格递增
    n1b = TreeNode(1)
    n3b = TreeNode(3)
    n5 = TreeNode(5)
    n7 = TreeNode(7)
    n2b = TreeNode(2, n1b, n3b)
    n6 = TreeNode(6, n5, n7)
    n4 = TreeNode(4, n2b, n6)
    assert sol.inorderTraversal(n4) == [1, 2, 3, 4, 5, 6, 7]

    # 含重复值：顺序按位置，不按大小
    d1 = TreeNode(2)
    d2 = TreeNode(2, d1)
    d3 = TreeNode(2, None, d2)
    assert sol.inorderTraversal(d3) == [2, 2, 2]

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
