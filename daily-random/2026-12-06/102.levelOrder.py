"""
题目：102. 二叉树的层序遍历 (levelOrder)
"""

from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==================== 题目描述 ====================
"""
给你二叉树的根节点 root，返回其节点值的层序遍历。
（即逐层地，从左到右访问所有节点）

示例 1：
输入：root = [3,9,20,null,null,15,7]
输出：[[3],[9,20],[15,7]]

示例 2：
输入：root = [1]
输出：[[1]]

示例 3：
输入：root = []
输出：[]

提示：
树中节点数目在范围 [0, 2000] 内
-1000 <= Node.val <= 1000
"""


# ==================== 代码实现 ====================
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque
        if not root: return []
        queue = deque([root])
        res = []
        while queue:
            cur_level, cur_size = [], len(queue)
            for _ in range(cur_size):
                node = queue.popleft()
                cur_level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(cur_level)
        return res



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


def test_solution():
    sol = Solution()

    # 示例
    assert sol.levelOrder(build([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert sol.levelOrder(build([1])) == [[1]]
    assert sol.levelOrder(build([])) == []

    # 空树
    assert sol.levelOrder(None) == []

    # 左斜树：每层只有一个节点
    assert sol.levelOrder(build([1, 2, None, 3, None, 4])) == [[1], [2], [3], [4]]

    # 右斜树：同上
    assert sol.levelOrder(build([1, None, 2, None, 3])) == [[1], [2], [3]]

    # 完全二叉树
    assert sol.levelOrder(build([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]]

    # 中间层有空位，下一层不能错位
    assert sol.levelOrder(build([1, 2, 3, None, 4, None, 5])) == [[1], [2, 3], [4, 5]]

    # 只缺左侧分支
    assert sol.levelOrder(build([1, None, 2, 3])) == [[1], [2], [3]]

    # 负值节点
    assert sol.levelOrder(build([-1, -2, -3, -4])) == [[-1], [-2, -3], [-4]]

    # 两层满树
    assert sol.levelOrder(build([0, 1, 2])) == [[0], [1, 2]]

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
