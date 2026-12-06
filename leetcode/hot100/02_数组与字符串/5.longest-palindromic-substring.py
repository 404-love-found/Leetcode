#
# @lc app=leetcode id=5 lang=python3
# @lcpr version=30404
#
# [5] Longest Palindromic Substring
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def longestPalindrome(self, s: str) -> str:
        
# @lc code=end

r"""
Given a string `s`, return _the longest_ _palindromic_ _substring_ in `s`.

**Example 1:**

**Input:** s = "babad"
**Output:** "bab"
**Explanation:** "aba" is also a valid answer.

**Example 2:**

**Input:** s = "cbbd"
**Output:** "bb"

**Constraints:**

-   `1 <= s.length <= 1000`
-   `s` consist of only digits and English letters.
"""



#
# @lcpr case=start
# "babad"\n
# @lcpr case=end

# @lcpr case=start
# "cbbd"\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().longestPalindrome, [
        # s, 期望输出
        ("babad", "bab"),
        ("cbbd", "bb"),
    ], judge="palindrome")  # 答案不唯一：只要是最长的回文子串就算对（比如 "aba" 也对）
