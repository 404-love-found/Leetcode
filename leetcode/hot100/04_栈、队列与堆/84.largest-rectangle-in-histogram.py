#
# @lc app=leetcode id=84 lang=python3
# @lcpr version=30404
#
# [84] Largest Rectangle in Histogram
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        
# @lc code=end

r"""
Given an array of integers `heights` representing the histogram's bar height where the width of each bar is `1`, return _the area of the largest rectangle in the histogram_.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram.jpg)

**Input:** heights = \[2,1,5,6,2,3\]
**Output:** 10
**Explanation:** The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/01/04/histogram-1.jpg)

**Input:** heights = \[2,4\]
**Output:** 4

**Constraints:**

-   `1 <= heights.length <= 10^5`
-   `0 <= heights[i] <= 10^4`
"""



#
# @lcpr case=start
# [2,1,5,6,2,3]\n
# @lcpr case=end

# @lcpr case=start
# [2,4]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().largestRectangleArea, [
        # heights, 期望输出
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
    ])
