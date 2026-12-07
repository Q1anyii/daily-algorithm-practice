"""
题目：48. 旋转图像 (rotate)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给定一个 n × n 的二维矩阵 matrix 表示一个图像。
请你将图像顺时针旋转 90 度。

你必须在原地旋转图像，这意味着你需要直接修改输入的二维矩阵。
请不要使用另一个矩阵来旋转图像。

示例 1：
输入：matrix = [[1,2,3],
                [4,5,6],
                [7,8,9]]
输出：[[7,4,1],
       [8,5,2],
       [9,6,3]]

示例 2：
输入：matrix = [[5,1,9,11],
                [2,4,8,10],
                [13,3,6,7],
                [15,14,12,16]]
输出：[[15,13,2,5],
       [14,3,4,1],
       [12,6,8,9],
       [16,7,10,11]]

提示：
n == matrix.length == matrix[i].length
1 <= n <= 20
-1000 <= matrix[i][j] <= 1000
"""


# ==================== 代码实现 ====================
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(n):
            left, right = 0, n - 1
            while left < right:
                matrix[i][left], matrix[i][right] = matrix[i][right], matrix[i][left]
                left += 1
                right -= 1



# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    sol.rotate(m1)
    assert m1 == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    m2 = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    sol.rotate(m2)
    assert m2 == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]

    # 边界：1×1
    m3 = [[1]]
    sol.rotate(m3)
    assert m3 == [[1]]

    # 边界：2×2
    m4 = [[1, 2], [3, 4]]
    sol.rotate(m4)
    assert m4 == [[3, 1], [4, 2]]

    # 负值与 0
    m5 = [[-3, 0, 5], [-7, 2, 9], [1, -1, 4]]
    sol.rotate(m5)
    assert m5 == [[1, -7, -3], [-1, 2, 0], [4, 9, 5]]

    # 5×5：验证行列下标换算
    m6 = [[i * 5 + j for j in range(5)] for i in range(5)]
    sol.rotate(m6)
    assert m6 == [[20, 15, 10, 5, 0],
                  [21, 16, 11, 6, 1],
                  [22, 17, 12, 7, 2],
                  [23, 18, 13, 8, 3],
                  [24, 19, 14, 9, 4]]

    # 旋转四次回到原样
    m7 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for _ in range(4):
        sol.rotate(m7)
    assert m7 == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
