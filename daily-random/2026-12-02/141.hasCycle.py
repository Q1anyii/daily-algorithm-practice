"""
题目：141. 环形链表 (hasCycle)
"""

from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ==================== 题目描述 ====================
"""
给你一个链表的头节点 head，判断链表中是否有环。

如果链表中有某个节点，可以通过连续跟踪 next 指针再次到达，则链表中存在环。
为了表示给定链表中的环，评测系统内部使用整数 pos 来表示链表尾连接到链表中的位置
（索引从 0 开始）。注意：pos 不作为参数进行传递，仅仅是为了标识链表的实际情况。

如果链表中存在环，则返回 true，否则返回 false。

示例 1：
输入：head = [3,2,0,-4], pos = 1
输出：true
解释：链表中有一个环，其尾部连接到第二个节点。

示例 2：
输入：head = [1,2], pos = 0
输出：true
解释：链表中有一个环，其尾部连接到第一个节点。

示例 3：
输入：head = [1], pos = -1
输出：false
解释：链表中没有环。

提示：
链表中节点的数目范围是 [0, 10^4]
-10^5 <= Node.val <= 10^5
pos 为 -1 或者链表中的一个有效索引
"""


# ==================== 代码实现 ====================
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if fast is slow:
                return True
        return False


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例 1：3->2->0->-4，尾部接回索引 1（值 2 的节点）
    n1 = ListNode(3)
    n2 = ListNode(2)
    n3 = ListNode(0)
    n4 = ListNode(-4)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n2
    assert sol.hasCycle(n1) is True

    # 示例 2：两节点成环，尾部接回头节点
    m1 = ListNode(1)
    m2 = ListNode(2)
    m1.next = m2
    m2.next = m1
    assert sol.hasCycle(m1) is True

    # 边界：单节点自环
    s1 = ListNode(1)
    s1.next = s1
    assert sol.hasCycle(s1) is True

    # 边界：单节点无环
    assert sol.hasCycle(ListNode(1)) is False

    # 边界：空链表
    assert sol.hasCycle(None) is False

    # 普通无环链表
    a1, a2, a3 = ListNode(1), ListNode(2), ListNode(3)
    a1.next = a2
    a2.next = a3
    assert sol.hasCycle(a1) is False

    # 长链无环 + 长链有环（验证不是只靠节点计数乱判）
    head = ListNode(0)
    cur = head
    for i in range(1, 50):
        cur.next = ListNode(i)
        cur = cur.next
    assert sol.hasCycle(head) is False
    cur.next = head.next.next
    assert sol.hasCycle(head) is True

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
