"""
题目：62. 不同路径 (uniquePaths)
"""


# ==================== 题目描述 ====================
"""
一个机器人位于一个 m x n 网格的左上角（起始点在下图中标记为 "Start"）。
机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角。

问总共有多少条不同的路径？

示例 1：
输入：m = 3, n = 7
输出：28

示例 2：
输入：m = 3, n = 2
输出：3
解释：从左上角开始，总共有 3 条路径可以到达右下角。
1. 向右 → 向下 → 向下
2. 向下 → 向下 → 向右
3. 向下 → 向右 → 向下

示例 3：
输入：m = 3, n = 3
输出：6

提示：
1 <= m, n <= 100
题目数据保证答案小于等于 2 * 10^9
"""


# ==================== 代码实现 ====================
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                dp[j] = dp[j] + dp[j - 1]
        return dp[n - 1]


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    assert sol.uniquePaths(3, 7) == 28
    assert sol.uniquePaths(3, 2) == 3
    assert sol.uniquePaths(3, 3) == 6

    # 边界：只有一行或一列时只有一条路径
    assert sol.uniquePaths(1, 1) == 1
    assert sol.uniquePaths(1, 100) == 1
    assert sol.uniquePaths(100, 1) == 1

    # 两格网格
    assert sol.uniquePaths(2, 2) == 2

    # 方形网格，答案来自组合数 C(18, 9)
    assert sol.uniquePaths(10, 10) == 48620

    # 长条网格
    assert sol.uniquePaths(2, 50) == 50
    assert sol.uniquePaths(50, 2) == 50

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
