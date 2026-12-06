"""
题目：300. 最长递增子序列 (lengthOfLIS)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给你一个整数数组 nums，找到其中最长严格递增子序列的长度。

子序列由原数组派生而来，删除（或不删除）数组中的元素而不改变其余元素的顺序。

示例 1：
输入：nums = [10,9,2,5,3,7,101,18]
输出：4
解释：最长递增子序列是 [2,3,7,101]，因此长度为 4。

示例 2：
输入：nums = [0,1,0,3,2,3]
输出：4

示例 3：
输入：nums = [7,7,7,7,7]
输出：1

提示：
1 <= nums.length <= 2500
-10^4 <= nums[i] <= 10^4

进阶：能把算法的时间复杂度降到 O(n log n) 吗？
"""


# ==================== 代码实现 ====================
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # if not nums: return 0
        # dp = [1] * len(nums)
        # for i in range(len(nums)):
        #     for j in range(i):
        #         if nums[i] > nums[j]:
        #             dp[i] = max(dp[i], dp[j] + 1)
        # return max(dp)

        tails = []
        for n in nums:
            left, right = 0, len(tails)
            while left < right:
                mid = (left + right) // 2
                if tails[mid] >= n:
                    right = mid
                else:
                    left = mid + 1
            if left == len(tails):
                tails.append(n)
            else:
                tails[left] = n
        return len(tails)


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    assert sol.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert sol.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
    assert sol.lengthOfLIS([7, 7, 7, 7, 7]) == 1

    # 单元素 / 空数组（约束里 length>=1，但接口上常见空输入）
    assert sol.lengthOfLIS([1]) == 1
    assert sol.lengthOfLIS([]) == 0

    # 严格递增：整条都是子序列
    assert sol.lengthOfLIS([1, 2, 3, 4, 5]) == 5

    # 严格递减：只能取一个
    assert sol.lengthOfLIS([5, 4, 3, 2, 1]) == 1

    # 有重复元素：相等不算递增
    assert sol.lengthOfLIS([1, 1, 2, 2, 3]) == 3
    assert sol.lengthOfLIS([2, 2]) == 1

    # 负值参与
    assert sol.lengthOfLIS([-3, -1, -2, 0, 5]) == 4
    assert sol.lengthOfLIS([-5, -4, -3]) == 3

    # 需要跳过前面的大元素
    assert sol.lengthOfLIS([4, 10, 4, 3, 8, 9]) == 3

    # 交替高低，验证不是简单取局部连续段
    assert sol.lengthOfLIS([1, 3, 2, 4, 3, 5]) == 4

    # 规模上界：2500 个递增元素，跑得动即可
    assert sol.lengthOfLIS(list(range(2500))) == 2500

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
