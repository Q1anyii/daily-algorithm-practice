"""
题目：79. 单词搜索 (exist)
"""

from typing import List


# ==================== 题目描述 ====================
"""
给定一个 m x n 二维字符网格 board 和一个字符串单词 word 。
如果 word 存在于网格中，返回 true ；否则，返回 false 。

单词必须按照字母顺序，通过相邻的单元格内的字母构成，
其中“相邻”单元格是那些水平相邻或垂直相邻的单元格。
同一个单元格内的字母不允许被重复使用。

示例 1：
输入：board = [["A","B","C","E"],
             ["S","F","C","S"],
             ["A","D","E","E"]], word = "ABCCED"
输出：true

示例 2：
输入：board = [["A","B","C","E"],
             ["S","F","C","S"],
             ["A","D","E","E"]], word = "SEE"
输出：true

示例 3：
输入：board = [["A","B","C","E"],
             ["S","F","C","S"],
             ["A","D","E","E"]], word = "ABCB"
输出：false

提示：
m == board.length
n = board[i].length
1 <= m, n <= 6
1 <= word.length <= 15
board 和 word 仅由大小写英文字母组成
"""


# ==================== 代码实现 ====================
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        from collections import Counter
        cnt_board = Counter(c for b in board for c in b)
        cnt_word = Counter(word)
        for ch in word:
            if cnt_word[ch] > cnt_board.get(ch, 0):
                return False

        m, n = len(board), len(board[0])
        used = [[False] * n for _ in range(m)]
        ast = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(i, j, idx):
            if idx == len(word): return True
            if i < 0 or i >= m or j < 0 or j >= n or used[i][j] or board[i][j] != word[idx]:
                return False
            used[i][j] = True
            for x, y in ast:
                if dfs(i + x, j + y, idx + 1):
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

    # 单格网格
    assert sol.exist([["a"]], "a") is True
    assert sol.exist([["a"]], "b") is False

    # 单行网格：不能跳过中间格子
    assert sol.exist([["a", "b", "c"]], "abc") is True
    assert sol.exist([["a", "b", "c"]], "ac") is False

    # 需要换方向回溯：A→B→D→C 在 2x2 网格里绕一圈
    assert sol.exist([["A", "B"], ["C", "D"]], "ABDC") is True
    assert sol.exist([["a", "b"], ["c", "d"]], "acdb") is True

    # 同一格不能重复使用
    assert sol.exist([["a", "a"]], "aaa") is False
    assert sol.exist([["a", "a"]], "aa") is True

    # 单词比格子总数还长，必然不存在
    assert sol.exist([["a"]], "aaaa") is False

    # 有解但要走蛇形：不允许斜向串接
    snake = [["a", "b"], ["d", "c"]]
    assert sol.exist(snake, "abcd") is True
    assert sol.exist([["a", "x"], ["x", "d"]], "ad") is False

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
