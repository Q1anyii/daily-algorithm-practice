"""
题目：300. 最长递增子序列 (lengthOfLIS)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给你一个整数数组 nums ，找到其中最长严格递增子序列的长度。

子序列是由数组派生而来的序列，删除（或不删除）数组中的元素
而不改变其余元素的顺序。例如，[3,6,2,7] 是数组
[0,3,1,6,2,2,7] 的子序列。

示例 1：
输入：nums = [10,9,2,5,3,7,101,18]
输出：4
解释：最长递增子序列是 [2,3,7,101]，因此长度为 4 。

示例 2：
输入：nums = [0,1,0,3,2,3]
输出：4

示例 3：
输入：nums = [7,7,7,7,7]
输出：1

提示：
1 <= nums.length <= 2500
-10^4 <= nums[i] <= 10^4
"""


# ==================== 代码实现 ====================
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []
        for x in nums:
            l, r = 0, len(tails)
            while l < r:
                mid = (l + r) // 2
                if tails[mid] < x:
                    l = mid + 1
                else:
                    r = mid
            if l == len(tails):
                tails.append(x)
            else:
                tails[l] = x
        return len(tails)


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    assert sol.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert sol.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
    assert sol.lengthOfLIS([7, 7, 7, 7, 7]) == 1

    # 边界：单元素 / 空数组
    assert sol.lengthOfLIS([1]) == 1
    assert sol.lengthOfLIS([]) == 0

    # 全递增、全递减
    assert sol.lengthOfLIS([1, 2, 3, 4, 5]) == 5
    assert sol.lengthOfLIS([5, 4, 3, 2, 1]) == 1

    # 严格递增：重复值不能连成更长子序列
    assert sol.lengthOfLIS([1, 1, 1, 2]) == 2
    assert sol.lengthOfLIS([2, 2, 1, 3]) == 2

    # 负数
    assert sol.lengthOfLIS([-100, -50, 0, 50]) == 4
    assert sol.lengthOfLIS([0, -1]) == 1

    # 递增与更优解交错：答案是 1,3,6,7,9,10
    assert sol.lengthOfLIS([1, 3, 6, 7, 9, 4, 10, 5, 6]) == 6

    # 峰值在中段，不能简单取连续上升段
    assert sol.lengthOfLIS([4, 10, 4, 3, 8, 9]) == 3

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
