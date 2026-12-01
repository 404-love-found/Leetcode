#
# @lc app=leetcode id=287 lang=python3
# @lcpr version=30404
#
# [287] Find the Duplicate Number
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        
# @lc code=end

r"""
Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive.

There is only **one repeated number** in `nums`, return _this repeated number_.

You must solve the problem **without** modifying the array `nums` and using only constant extra space.

**Example 1:**

**Input:** nums = \[1,3,4,2,2\]
**Output:** 2

**Example 2:**

**Input:** nums = \[3,1,3,4,2\]
**Output:** 3

**Example 3:**

**Input:** nums = \[3,3,3,3,3\]
**Output:** 3

**Constraints:**

-   `1 <= n <= 10^5`
-   `nums.length == n + 1`
-   `1 <= nums[i] <= n`
-   All the integers in `nums` appear only **once** except for **precisely one integer** which appears **two or more** times.

**Follow up:**

-   How can we prove that at least one duplicate number must exist in `nums`?
-   Can you solve the problem in linear runtime complexity?
"""



#
# @lcpr case=start
# [1,3,4,2,2]\n
# @lcpr case=end

# @lcpr case=start
# [3,1,3,4,2]\n
# @lcpr case=end

# @lcpr case=start
# [3,3,3,3,3]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().findDuplicate, [
        # nums, 期望输出
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([3, 3, 3, 3, 3], 3),
    ])
