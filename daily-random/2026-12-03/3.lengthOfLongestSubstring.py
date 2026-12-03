"""
题目：3. 无重复字符的最长子串 (lengthOfLongestSubstring)
"""


# ==================== 题目描述 ====================
"""
给定一个字符串 s，请你找出其中不含有重复字符的最长子串的长度。

示例 1：
输入: s = "abcabcbb"
输出: 3
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。

示例 2：
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。

示例 3：
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是子串的长度，"pwke" 是一个子序列，不是子串。

提示：
0 <= s.length <= 5 * 10^4
s 由英文字母、数字、符号和空格组成
"""


# ==================== 代码实现 ====================
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        from collections import defaultdict
        pos = defaultdict(int)
        left = max_len = 0
        for right, ch in enumerate(s):
            if ch in pos:
                left = max(left, pos[ch] + 1)
            pos[ch] = right
            max_len = max(max_len, right - left + 1)
        return max_len


# ==================== 测试用例 ====================
def test_solution():
    sol = Solution()
    # 示例
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3

    # 边界：空串
    assert sol.lengthOfLongestSubstring("") == 0
    # 边界：单字符
    assert sol.lengthOfLongestSubstring("a") == 1
    assert sol.lengthOfLongestSubstring(" ") == 1
    # 两个不重复
    assert sol.lengthOfLongestSubstring("au") == 2

    # 陷阱：重复字符出现在 left 之前，left 不能回退
    assert sol.lengthOfLongestSubstring("abba") == 2
    # 陷阱：重复字符出现时窗口需要向右收缩
    assert sol.lengthOfLongestSubstring("dvdf") == 3
    # 全程不重复
    long_uniq = "abcdefghijklmnopqrstuvwxyz0123456789"
    assert sol.lengthOfLongestSubstring(long_uniq) == len(long_uniq)
    # 末尾才出现重复，最长子串靠后
    assert sol.lengthOfLongestSubstring("aaaaabcde") == 5
    # 交替字符
    assert sol.lengthOfLongestSubstring("abababab") == 2
    # 含空格与符号
    assert sol.lengthOfLongestSubstring(" !@#$%^&*()") == 11

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
