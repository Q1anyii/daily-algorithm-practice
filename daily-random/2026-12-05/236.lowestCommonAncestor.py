"""
题目：236. 二叉树的最近公共祖先 (lowestCommonAncestor)
"""

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ==================== 题目描述 ====================
"""
给定一个二叉树，找到该树中两个指定节点的最近公共祖先。

最近公共祖先的定义为：对于有根树 T 的两个节点 p、q，最近公共祖先表示为一个节点 x，
满足 x 是 p、q 的祖先且 x 的深度尽可能大（一个节点也可以是它自己的祖先）。

示例 1：
输入：root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
输出：3
解释：节点 5 和节点 1 的最近公共祖先是节点 3。

示例 2：
输入：root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
输出：5
解释：节点 5 和节点 4 的最近公共祖先是节点 5，因为根据定义最近公共祖先节点可以为节点本身。

示例 3：
输入：root = [1,2], p = 1, q = 2
输出：1

提示：
树中节点数目在范围 [2, 10^5] 内
-10^9 <= Node.val <= 10^9
所有 Node.val 互不相同
p != q
p 和 q 均存在于给定的二叉树中
"""


# ==================== 代码实现 ====================
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right: return root
        return left if left else right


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


def find(root, val):
    """按值找节点（题目保证 val 互不相同）"""
    stack = [root]
    while stack:
        n = stack.pop()
        if n is None:
            continue
        if n.val == val:
            return n
        stack.append(n.left)
        stack.append(n.right)
    return None


def test_solution():
    sol = Solution()

    #        3
    #       / \
    #      5   1
    #     / \ / \
    #    6  2 0  8
    #      / \
    #     7   4
    vals = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]

    def case(pv, qv, expect):
        root = build(vals)
        res = sol.lowestCommonAncestor(root, find(root, pv), find(root, qv))
        assert res is not None, f'返回 None：p={pv}, q={qv}'
        assert res.val == expect, f'p={pv}, q={qv} 期望 {expect}，实际 {res.val}'

    # 示例：分居左右两棵子树 → 根
    case(5, 1, 3)
    # 示例：一个是另一个的祖先 → 祖先本身
    case(5, 4, 5)
    # 兄弟节点 → 父节点
    case(7, 4, 2)
    # 同一个父节点下的左右子节点
    case(6, 2, 5)
    # 对称的另一侧
    case(0, 8, 1)
    # 跨层：深层节点与浅层节点
    case(7, 1, 3)
    case(4, 6, 5)

    # 示例 3：只有两个节点，根即答案
    root = build([1, 2])
    assert sol.lowestCommonAncestor(root, root, find(root, 2)) is root

    # 退化：左斜树，深层节点与根
    root = build([1, 2, None, 3, None, 4])
    assert sol.lowestCommonAncestor(root, find(root, 1), find(root, 4)).val == 1
    # 退化：左斜树，两个深层节点 → 较浅的那个
    root = build([1, 2, None, 3, None, 4])
    assert sol.lowestCommonAncestor(root, find(root, 3), find(root, 4)).val == 3

    # 退化：右斜树
    root = build([1, None, 2, None, 3])
    assert sol.lowestCommonAncestor(root, find(root, 2), find(root, 3)).val == 2

    # 负数，验证靠节点身份而不是靠值
    root = build([-1, -2, -3])
    assert sol.lowestCommonAncestor(root, find(root, -2), find(root, -3)).val == -1

    # p 就是根
    root = build(vals)
    assert sol.lowestCommonAncestor(root, root, find(root, 7)).val == 3

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
