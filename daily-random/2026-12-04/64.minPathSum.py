"""
题目：64. 最小路径和 (minPathSum)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给定一个包含非负整数的 m x n 网格 grid，请找出一条从左上角到右下角的路径，
使得路径上的数字总和为最小。

说明：每次只能向下或者向右移动一步。

示例 1：
输入：grid = [[1,3,1],
             [1,5,1],
             [4,2,1]]
输出：7
解释：因为路径 1→3→1→1→1 的总和最小。

示例 2：
输入：grid = [[1,2,3],[4,5,6]]
输出：12

提示：
m == grid.length
n == grid[i].length
1 <= m, n <= 200
0 <= grid[i][j] <= 200
"""


# ==================== 代码实现 ====================
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [0] * n
        for i in range(m):
            for j in range(n):
                if i == 0:
                    dp[j] = dp[j - 1] + grid[i][j]
                elif j == 0:
                    dp[j] = dp[j] + grid[i][j]
                elif i == 0 and j == 0:
                    dp[j] = grid[i][j]
                else:
                    dp[j] = min(dp[j], dp[j - 1]) + grid[i][j]
        return dp[-1]


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    assert sol.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert sol.minPathSum([[1, 2, 3], [4, 5, 6]]) == 12

    # 边界：单格
    assert sol.minPathSum([[1]]) == 1
    assert sol.minPathSum([[0]]) == 0

    # 边界：只有一行 / 只有一列（没有选择余地，只能全加）
    assert sol.minPathSum([[1, 2, 3]]) == 6
    assert sol.minPathSum([[1], [2], [3]]) == 6
    assert sol.minPathSum([[1, 2], [1, 1]]) == 3

    # 边界：第一列必须走通，验证 j == 0 的分支
    assert sol.minPathSum([[1, 9], [9, 1], [9, 1]]) == 12
    # 边界：第一行必须走通，验证 i == 0 的分支
    assert sol.minPathSum([[1, 9, 9], [9, 9, 1]]) == 20

    # 坑：第一列出现大值时，若第一列没单独处理会取到上方的错误值
    assert sol.minPathSum([[1, 100, 100], [1, 100, 100], [1, 1, 1]]) == 5
    # 坑：第一行出现大值时，若第一行没单独处理会取到左侧的错误值
    assert sol.minPathSum([[1, 1, 1], [100, 100, 1], [100, 100, 1]]) == 5
    # 坑：第一列若没单独处理、误用本行最后一格的原始值，会算成 1（正确是 100）
    assert sol.minPathSum([[100, 0, 1], [1, 0, 0]]) == 100

    # 全 0 网格
    assert sol.minPathSum([[0, 0], [0, 0]]) == 0

    # 大值
    assert sol.minPathSum([[200, 200], [200, 200]]) == 600

    # 非方阵，且最优路径贴边走
    assert sol.minPathSum([[5, 1, 9], [9, 1, 9], [9, 1, 9], [9, 9, 1]]) == 18

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
