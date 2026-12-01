"""
题目：206. 反转链表 (reverseList)
"""

from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ==================== 题目描述 ====================
"""
给你单链表的头节点 head，请你反转链表，并返回反转后的链表。

示例 1：
输入：head = [1,2,3,4,5]
输出：[5,4,3,2,1]

示例 2：
输入：head = []
输出：[]

示例 3：
输入：head = [1]
输出：[1]

提示：
链表中节点的数目范围是 [0, 5000]
-5000 <= Node.val <= 5000
"""


# ==================== 代码实现 ====================
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur, prev = head, None
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        return prev


# ==================== 测试用例 ====================
def build_list(vals: List[int]) -> Optional[ListNode]:
    """按数组构造链表（空数组返回 None）。"""
    dummy = ListNode(0)
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> List[int]:
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    return vals


def test_solution():
    sol = Solution()
    # 示例
    assert to_list(sol.reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    # 边界：空链表
    assert sol.reverseList(None) is None
    assert to_list(sol.reverseList(build_list([]))) == []
    # 边界：单节点
    assert to_list(sol.reverseList(build_list([1]))) == [1]
    # 两个节点（原尾变头）
    assert to_list(sol.reverseList(build_list([1, 2]))) == [2, 1]
    # 含重复值与负数
    assert to_list(sol.reverseList(build_list([-1, 0, -1]))) == [-1, 0, -1]
    # 不能改动原链表的校验：反转结果长度必须一致
    assert len(to_list(sol.reverseList(build_list([7, 8, 9])))) == 3
    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
