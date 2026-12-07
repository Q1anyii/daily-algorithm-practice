"""
题目：20. 有效的括号 (isValid)
"""


# ==================== 题目描述 ====================
"""
给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s，判断字符串是否有效。

有效字符串需满足：
1. 左括号必须用相同类型的右括号闭合。
2. 左括号必须以正确的顺序闭合。
3. 每个右括号都有一个对应的相同类型的左括号。

示例 1：
输入：s = "()"
输出：true

示例 2：
输入：s = "()[]{}"
输出：true

示例 3：
输入：s = "(]"
输出：false

示例 4：
输入：s = "([])"
输出：true

提示：
1 <= s.length <= 10^4
s 仅由括号 '()[]{}' 组成
"""


# ==================== 代码实现 ====================
class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {"}":"{", "]":"[", ")":"("}
        stack = []
        for ch in s:
            if ch not in mapping:
                stack.append(ch)
            else:
                if not stack or stack.pop() != mapping[ch]:
                    return False
        return len(stack) == 0


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()

    # 示例
    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([])") is True

    # 嵌套与交错
    assert sol.isValid("{[]}") is True
    assert sol.isValid("([)]") is False
    assert sol.isValid("{[()]}") is True

    # 边界：空串、单个括号、只有左/只有右
    assert sol.isValid("") is True
    assert sol.isValid("(") is False
    assert sol.isValid(")") is False

    # 类型对但顺序错
    assert sol.isValid(")(") is False
    assert sol.isValid("(){}}{") is False

    # 深层嵌套
    assert sol.isValid("(" * 5000 + ")" * 5000) is True
    assert sol.isValid("(" * 5000 + "]" * 5000) is False

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
