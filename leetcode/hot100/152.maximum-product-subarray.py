#
# @lc app=leetcode id=152 lang=python3
# @lcpr version=30404
#
# [152] Maximum Product Subarray
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
# @lc code=end

r"""
Given an integer array `nums`, find a subarray that has the largest product, and return _the product_.

The test cases are generated so that the answer will fit in a **32-bit** integer.

**Note** that the product of an array with a single element is the value of that element.

**​​​​​​​Example 1:**

**Input:** nums = \[2,3,-2,4\]
**Output:** 6
**Explanation:** \[2,3\] has the largest product 6.

**Example 2:**

**Input:** nums = \[-2,0,-1\]
**Output:** 0
**Explanation:** The result cannot be 2, because \[-2,-1\] is not a subarray.

**Constraints:**

-   `1 <= nums.length <= 2 * 10^4`
-   `-10 <= nums[i] <= 10`
-   The product of any subarray of `nums` is **guaranteed** to fit in a **32-bit** integer.
"""



#
# @lcpr case=start
# [2,3,-2,4]\n
# @lcpr case=end

# @lcpr case=start
# [-2,0,-1]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().maxProduct, [
        # nums, 期望输出
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
    ])
