#
# @lc app=leetcode id=17 lang=python3
# @lcpr version=30404
#
# [17] Letter Combinations of a Phone Number
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        
# @lc code=end

r"""
Given a string containing digits from `2-9` inclusive, return all possible letter combinations that the number could represent. Return the answer in **any order**.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

![](https://assets.leetcode.com/uploads/2022/03/15/1200px-telephone-keypad2svg.png)

**Example 1:**

**Input:** digits = "23"
**Output:** \["ad","ae","af","bd","be","bf","cd","ce","cf"\]

**Example 2:**

**Input:** digits = "2"
**Output:** \["a","b","c"\]

**Constraints:**

-   `1 <= digits.length <= 4`
-   `digits[i]` is a digit in the range `['2', '9']`.
"""



#
# @lcpr case=start
# "23"\n
# @lcpr case=end

# @lcpr case=start
# "2"\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().letterCombinations, [
        # digits, 期望输出
        ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        ("2", ["a", "b", "c"]),
    ], any_order=True)  # 题目说可以按任意顺序返回，比较时不看顺序
