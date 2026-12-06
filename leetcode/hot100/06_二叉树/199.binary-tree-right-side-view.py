#
# @lc app=leetcode id=199 lang=python3
# @lcpr version=30404
#
# [199] Binary Tree Right Side View
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        
# @lc code=end

r"""
Given the `root` of a binary tree, imagine yourself standing on the **right side** of it, return _the values of the nodes you can see ordered from top to bottom_.

**Example 1:**

**Input:** root = \[1,2,3,null,5,null,4\]

**Output:** \[1,3,4\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpd5jn43fs-1.png)

**Example 2:**

**Input:** root = \[1,2,3,4,null,null,null,5\]

**Output:** \[1,3,4,5\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/11/24/tmpkpe40xeh-1.png)

**Example 3:**

**Input:** root = \[1,null,3\]

**Output:** \[1,3\]

**Example 4:**

**Input:** root = \[\]

**Output:** \[\]

**Constraints:**

-   The number of nodes in the tree is in the range `[0, 100]`.
-   `-100 <= Node.val <= 100`
"""



#
# @lcpr case=start
# [1,2,3,null,5,null,4]\n
# @lcpr case=end

# @lcpr case=start
# [1,2,3,4,null,null,null,5]\n
# @lcpr case=end

# @lcpr case=start
# [1,null,3]\n
# @lcpr case=end

# @lcpr case=start
# []\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().rightSideView, [
        # root, 期望输出
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
        ([1, None, 3], [1, 3]),
        ([], []),
    ])
