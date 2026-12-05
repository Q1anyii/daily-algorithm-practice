"""
题目：74. 搜索二维矩阵 (searchMatrix)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给你一个满足下述两条属性的 m x n 整数矩阵 matrix：

- 每行中的整数从左到右按非严格递增顺序排列。
- 每行的第一个整数大于前一行的最后一个整数。

给你一个整数 target，如果 target 在矩阵中，返回 true；否则，返回 false。

要求：时间复杂度 O(log(m * n))。

示例 1：
输入：matrix = [[1, 3, 5, 7],
                [10,11,16,20],
                [23,30,34,60]], target = 3
输出：true

示例 2：
输入：matrix = [[1, 3, 5, 7],
                [10,11,16,20],
                [23,30,34,60]], target = 13
输出：false

提示：
m == matrix.length
n == matrix[i].length
1 <= m, n <= 100
-10^4 <= matrix[i][j], target <= 10^4
"""


# ==================== 代码实现 ====================
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 拉长成一个一维数组
        if not matrix: return False
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n
        while left < right:
            mid = (left + right) // 2
            cur = matrix[mid // n][mid % n]
            if target == cur: return True
            elif target > cur: left = mid + 1
            else: right = mid
        return False



# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]

    # 示例
    assert sol.searchMatrix(matrix, 3) is True
    assert sol.searchMatrix(matrix, 13) is False

    # 边界：最小值 / 最大值
    assert sol.searchMatrix(matrix, 1) is True
    assert sol.searchMatrix(matrix, 60) is True
    # 边界：比最小值还小 / 比最大值还大
    assert sol.searchMatrix(matrix, 0) is False
    assert sol.searchMatrix(matrix, 61) is False
    assert sol.searchMatrix(matrix, -1) is False

    # 边界：行末与下一行行首相邻的位置
    assert sol.searchMatrix(matrix, 7) is True
    assert sol.searchMatrix(matrix, 10) is True
    assert sol.searchMatrix(matrix, 8) is False

    # 每一行的最后一个元素
    for last in (7, 20, 60):
        assert sol.searchMatrix(matrix, last) is True

    # 只有一行
    assert sol.searchMatrix([[1, 3, 5, 7, 9]], 9) is True
    assert sol.searchMatrix([[1, 3, 5, 7, 9]], 7) is True
    assert sol.searchMatrix([[1, 3, 5, 7, 9]], 4) is False

    # 只有一列
    assert sol.searchMatrix([[1], [3], [5]], 3) is True
    assert sol.searchMatrix([[1], [3], [5]], 5) is True
    assert sol.searchMatrix([[1], [3], [5]], 4) is False

    # 单格
    assert sol.searchMatrix([[5]], 5) is True
    assert sol.searchMatrix([[5]], 4) is False

    # 负值矩阵
    neg = [[-10, -8, -5], [-3, 0, 2], [4, 7, 9]]
    assert sol.searchMatrix(neg, -10) is True
    assert sol.searchMatrix(neg, -6) is False
    assert sol.searchMatrix(neg, 0) is True
    assert sol.searchMatrix(neg, 9) is True

    # 行内允许重复（非严格递增）
    dup = [[1, 1, 3], [4, 4, 4], [7, 9, 9]]
    assert sol.searchMatrix(dup, 4) is True
    assert sol.searchMatrix(dup, 8) is False

    # 100 x 100 全铺开的递增矩阵，验证不越界
    big = [[i * 100 + j for j in range(100)] for i in range(100)]
    assert sol.searchMatrix(big, 0) is True
    assert sol.searchMatrix(big, 9999) is True
    assert sol.searchMatrix(big, 5000) is True
    assert sol.searchMatrix(big, 10000) is False

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
