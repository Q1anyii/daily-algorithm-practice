"""
题目：199. 二叉树的右视图 (rightSideView)
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==================== 题目描述 ====================
"""
给定一个二叉树的根节点 root，想象自己站在它的右侧，按照从顶部到底部的顺序，
返回从右侧所能看到的节点值。

示例 1：
输入: [1,2,3,null,5,null,4]
输出: [1,3,4]

示例 2：
输入: [1,null,3]
输出: [1,3]

示例 3：
输入: []
输出: []

提示：
二叉树的节点个数的范围是 [0, 100]
-100 <= Node.val <= 100
"""


# ==================== 代码实现 ====================
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #二叉树右视图
        if not root: return []
        from collections import deque
        queue = deque([root])
        res = []
        while queue:
            cur_size = len(queue)
            for i in range(cur_size):
                node = queue.popleft()
                if i == cur_size - 1: res.append(node.val)
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)
        return res


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例：左右都有、层间有空缺
    n5 = TreeNode(5)
    n4 = TreeNode(4)
    n2 = TreeNode(2, None, n5)
    n3 = TreeNode(3, None, n4)
    root = TreeNode(1, n2, n3)
    assert sol.rightSideView(root) == [1, 3, 4]

    # 边界：空树
    assert sol.rightSideView(None) == []

    # 边界：单节点
    assert sol.rightSideView(TreeNode(1)) == [1]

    # 左斜树：每层只有一个节点，右侧看到的就是这条链
    l3 = TreeNode(3)
    l2 = TreeNode(2, l3)
    l1 = TreeNode(1, l2)
    assert sol.rightSideView(l1) == [1, 2, 3]

    # 右斜树
    r3 = TreeNode(7)
    r2 = TreeNode(3, None, r3)
    r1 = TreeNode(1, None, r2)
    assert sol.rightSideView(r1) == [1, 3, 7]

    # 左子树更深：第 3 层右侧为空，要取左边的节点
    deep4 = TreeNode(4)
    left2 = TreeNode(2, deep4)
    right2 = TreeNode(3)
    mixed = TreeNode(1, left2, right2)
    assert sol.rightSideView(mixed) == [1, 3, 4]

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
