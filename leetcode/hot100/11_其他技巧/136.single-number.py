#
# @lc app=leetcode id=136 lang=python3
# @lcpr version=30404
#
# [136] Single Number
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        
# @lc code=end

r"""
Given a **non-empty** array of integers `nums`, every element appears _twice_ except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

**Example 1:**

**Input:** nums = \[2,2,1\]

**Output:** 1

**Example 2:**

**Input:** nums = \[4,1,2,1,2\]

**Output:** 4

**Example 3:**

**Input:** nums = \[1\]

**Output:** 1

**Constraints:**

-   `1 <= nums.length <= 3 * 10^4`
-   `-3 * 10^4 <= nums[i] <= 3 * 10^4`
-   Each element in the array appears twice except for one element which appears only once.
"""



#
# @lcpr case=start
# [2,2,1]\n
# @lcpr case=end

# @lcpr case=start
# [4,1,2,1,2]\n
# @lcpr case=end

# @lcpr case=start
# [1]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().singleNumber, [
        # nums, 期望输出
        ([2, 2, 1], 1),
        ([4, 1, 2, 1, 2], 4),
        ([1], 1),
    ])
