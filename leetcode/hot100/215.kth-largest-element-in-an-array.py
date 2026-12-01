#
# @lc app=leetcode id=215 lang=python3
# @lcpr version=30404
#
# [215] Kth Largest Element in an Array
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        
# @lc code=end

r"""
Given an integer array `nums` and an integer `k`, return _the_ `k^th` _largest element in the array_.

Note that it is the `k^th` largest element in the sorted order, not the `k^th` distinct element.

Can you solve it without sorting?

**Example 1:**

**Input:** nums = \[3,2,1,5,6,4\], k = 2
**Output:** 5

**Example 2:**

**Input:** nums = \[3,2,3,1,2,4,5,5,6\], k = 4
**Output:** 4

**Constraints:**

-   `1 <= k <= nums.length <= 10^5`
-   `-10^4 <= nums[i] <= 10^4`
"""



#
# @lcpr case=start
# [3,2,1,5,6,4]\n2\n
# @lcpr case=end

# @lcpr case=start
# [3,2,3,1,2,4,5,5,6]\n4\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().findKthLargest, [
        # nums, k, 期望输出
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
    ])
