#
# @lc app=leetcode id=131 lang=python3
# @lcpr version=30404
#
# [131] Palindrome Partitioning
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        
# @lc code=end

r"""
Given a string `s`, partition `s` such that every substring of the partition is a **palindrome**. Return _all possible palindrome partitioning of_ `s`.

**Example 1:**

**Input:** s = "aab"
**Output:** \[\["a","a","b"\],\["aa","b"\]\]

**Example 2:**

**Input:** s = "a"
**Output:** \[\["a"\]\]

**Constraints:**

-   `1 <= s.length <= 16`
-   `s` contains only lowercase English letters.
"""



#
# @lcpr case=start
# "aab"\n
# @lcpr case=end

# @lcpr case=start
# "a"\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().partition, [
        # s, 期望输出
        ("aab", [["a", "a", "b"], ["aa", "b"]]),
        ("a", [["a"]]),
    ], any_order=True)  # 题目说可以按任意顺序返回，比较时不看顺序
