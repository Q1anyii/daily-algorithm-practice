"""
题目：1. 两数之和 (twoSum)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出
和为目标值 target 的那两个整数，并返回它们的数组下标。

你可以假设每种输入只会对应一个答案，并且你不能使用两次相同的元素。
你可以按任意顺序返回答案。

示例 1：
输入：nums = [2,7,11,15], target = 9
输出：[0,1]
解释：因为 nums[0] + nums[1] == 9，返回 [0, 1]。

示例 2：
输入：nums = [3,2,4], target = 6
输出：[1,2]

示例 3：
输入：nums = [3,3], target = 6
输出：[0,1]

提示：
2 <= nums.length <= 10^4
-10^9 <= nums[i] <= 10^9
-10^9 <= target <= 10^9
只会存在一个有效答案
"""


# ==================== 代码实现 ====================
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            diff = target- nums[i]
            if diff in seen:
                return [seen[diff], i]
            seen[nums[i]] = i
        return []


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    def check(nums, target, expected):
        res = sol.twoSum(nums, target)
        assert res is not None, f'返回了 None：nums={nums}, target={target}'
        assert len(res) == 2, f'应返回两个下标：nums={nums}, target={target}, got={res}'
        assert res[0] != res[1], f'同一个元素被用了两次：{res}'
        assert sorted(res) == sorted(expected), f'期望 {expected}，实际 {res}'

    # 示例
    check([2, 7, 11, 15], 9, [0, 1])
    check([3, 2, 4], 6, [1, 2])
    check([3, 3], 6, [0, 1])

    # 坑：答案在下标 1、2，不能返回 [0, 0]（同一元素用两次）
    check([3, 2, 4], 6, [1, 2])
    # 坑：重复值，两个 3 分别位于 0 和 1
    check([3, 3], 6, [0, 1])
    # 坑：先出现的值不是答案，必须等后面的配对
    check([-1, -2, -3, -4, -5], -8, [2, 4])
    # 负数与正数混合
    check([-3, 4, 3, 90], 0, [0, 2])
    # 含 0
    check([0, 4, 3, 0], 0, [0, 3])
    # 大值边界
    check([1000000000, -1000000000, 5], 0, [0, 1])
    # 答案在数组最末尾
    check([1, 2, 3, 4, 5, 6], 11, [4, 5])
    # 答案在数组最开头
    check([1, 2, 3, 4], 3, [0, 1])

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
