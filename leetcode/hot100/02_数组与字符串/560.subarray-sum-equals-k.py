#
# @lc app=leetcode id=560 lang=python3
# @lcpr version=30404
#
# [560] Subarray Sum Equals K
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
# @lc code=end

r"""
Given an array of integers `nums` and an integer `k`, return _the total number of subarrays whose sum equals to_ `k`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

**Input:** nums = \[1,1,1\], k = 2
**Output:** 2

**Example 2:**

**Input:** nums = \[1,2,3\], k = 3
**Output:** 2

**Constraints:**

-   `1 <= nums.length <= 2 * 10^4`
-   `-1000 <= nums[i] <= 1000`
-   `-10^7 <= k <= 10^7`
"""



#
# @lcpr case=start
# [1,1,1]\n2\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3]\n3\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().subarraySum, [
        # nums, k, 期望输出
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
    ])
