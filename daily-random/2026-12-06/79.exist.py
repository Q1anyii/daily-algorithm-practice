"""
题目：79. 单词搜索 (exist)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给定一个 m x n 二维字符网格 board 和一个字符串单词 word。
如果 word 存在于网格中，返回 true；否则，返回 false。

单词必须按照字母顺序，通过相邻的单元格内的字母构成，其中「相邻」单元格是那些
水平相邻或垂直相邻的单元格。同一个单元格内的字母不允许被重复使用。

示例 1：
输入：board = [["A","B","C","E"],
               ["S","F","C","S"],
               ["A","D","E","E"]], word = "ABCCED"
输出：true

示例 2：
输入：board = 同上, word = "SEE"
输出：true

示例 3：
输入：board = 同上, word = "ABCB"
输出：false

提示：
m == board.length
n == board[i].length
1 <= m, n <= 6
1 <= word.length <= 15
board 和 word 仅由大小写英文字母组成
"""


# ==================== 代码实现 ====================
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board: return False
        m, n = len(board), len(board[0])
        used = [[False] * n for _ in range(m)]
        arr = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        def dfs(i: int, j: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if i < 0 or i >= m or j < 0 or j >= n or used[i][j] or board[i][j] != word[idx]:
                return False
            used[i][j] = True
            for x, y in arr:
                if dfs(i + x, y + j, idx + 1):
                    return True
            used[i][j] = False
            return False

        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True
        return False


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()
    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]

    # 示例
    assert sol.exist(board, "ABCCED") is True
    assert sol.exist(board, "SEE") is True
    assert sol.exist(board, "ABCB") is False

    # 单格
    assert sol.exist([["a"]], "a") is True
    assert sol.exist([["a"]], "b") is False
    # 单词比格子多，必然 false
    assert sol.exist([["a"]], "aa") is False

    # 同一格不能被重复使用：单元格数量不够时必须 false
    assert sol.exist([["a", "a"]], "aa") is True        # 两个不同格子
    assert sol.exist([["a", "a"]], "aaa") is False      # 只有两格，凑不出 3 个 a

    # 只能走水平/垂直，对角线不算相邻
    assert sol.exist([["a", "b"], ["c", "d"]], "ad") is False
    assert sol.exist([["a", "b"], ["c", "d"]], "acd") is True

    # 需要拐弯：起点在中间，路径先竖后横
    assert sol.exist([["C", "A", "A"], ["A", "A", "A"], ["B", "C", "D"]], "AAB") is True

    # 起点不在左上角
    assert sol.exist([["x", "x", "x"], ["x", "S", "x"], ["x", "E", "x"]], "SE") is True

    # 单词正好铺满一行
    assert sol.exist([["a", "b", "c", "d"]], "abcd") is True
    assert sol.exist([["a", "b", "c", "d"]], "abdc") is False

    # 整块同字母，长路径
    assert sol.exist([["a"] * 3 for _ in range(3)], "aaaaaaaaa") is True    # 9 格刚好走满
    assert sol.exist([["a"] * 3 for _ in range(3)], "aaaaaaaaaa") is False  # 10 个字母超格数

    # 首字母出现多次，但只有某一个起点能走通
    assert sol.exist([["a", "b"], ["b", "a"]], "aba") is True

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
