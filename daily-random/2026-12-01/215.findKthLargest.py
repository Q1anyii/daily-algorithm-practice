"""
题目：215. 数组中的第 K 个最大元素 (findKthLargest)
"""
import random
from typing import List, Optional

# ==================== 题目描述 ====================
"""
给定整数数组 nums 和整数 k，请返回数组中第 k 个最大的元素。

请注意，你需要找的是数组排序后的第 k 个最大的元素，而不是第 k 个不同的元素。
请设计并实现时间复杂度为 O(n) 的算法解决此问题。

示例 1：
输入: nums = [3,2,1,5,6,4], k = 2
输出: 5

示例 2：
输入: nums = [3,2,3,1,2,4,5,5,6], k = 4
输出: 4

提示：
1 <= k <= nums.length <= 10^5
-10^4 <= nums[i] <= 10^4
"""


# ==================== 代码实现 ====================
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # import heapq
        # heap = nums[:k]
        # heapq.heapify(heap)
        # for n in nums[k:]:
        #     if n > heap[0]:
        #         heapq.heapreplace(heap, n)
        # return heap[0]

        def quick_select(s_nums, target):
            pivot = random.choice(s_nums)
            small, equal, large = [], [], []
            for n in s_nums:
                if n > pivot:
                    large.append(n)
                elif n < pivot:
                    small.append(n)
                else:
                    equal.append(n)
            if target <= len(large):
                return quick_select(large, target)
            elif target > len(large) + len(equal):
                return quick_select(small, target - len(large) - len(equal))
            else:
                return pivot
        
        return quick_select(nums, k)





# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()
    # 示例
    assert sol.findKthLargest([3, 2, 1, 5, 6, 4], k=2) == 5
    assert sol.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], k=4) == 4
    # 边界：单元素
    assert sol.findKthLargest([1], k=1) == 1
    # 边界：全负数且重复
    assert sol.findKthLargest([-1, -1], k=2) == -1
    # 重复值：第 k 大按排序位置算，不按不同元素算
    assert sol.findKthLargest([2, 2, 2, 2], k=3) == 2
    # k = 1（最大值）与 k = n（最小值）
    assert sol.findKthLargest([2, 1], k=1) == 2
    assert sol.findKthLargest([2, 1], k=2) == 1
    # 负数混合
    assert sol.findKthLargest([5, 2, 4, 1, 3, 6, 0], k=4) == 3
    assert sol.findKthLargest([-5, -2, -9, -1], k=3) == -5
    # 较大规模：验证不是靠全排序硬过
    big = list(range(10000, 0, -1))
    assert sol.findKthLargest(big, k=1) == 10000
    assert sol.findKthLargest(big, k=10000) == 1
    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
