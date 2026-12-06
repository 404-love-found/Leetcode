#
# @lc app=leetcode id=98 lang=python3
# @lcpr version=30404
#
# [98] Validate Binary Search Tree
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
    def isValidBST(self, root: TreeNode | None) -> bool:
        
# @lc code=end

r"""
Given the `root` of a binary tree, _determine if it is a valid binary search tree (BST)_.

A **valid BST** is defined as follows:

-   The left subtree of a node contains only nodes with keys **strictly less than** the node's key.
-   The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
-   Both the left and right subtrees must also be binary search trees.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/12/01/tree1.jpg)

**Input:** root = \[2,1,3\]
**Output:** true

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/12/01/tree2.jpg)

**Input:** root = \[5,1,4,null,null,3,6\]
**Output:** false
**Explanation:** The root node's value is 5 but its right child's value is 4.

**Constraints:**

-   The number of nodes in the tree is in the range `[1, 10^4]`.
-   `-2^31 <= Node.val <= 2^31 - 1`
"""



#
# @lcpr case=start
# [2,1,3]\n
# @lcpr case=end

# @lcpr case=start
# [5,1,4,null,null,3,6]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().isValidBST, [
        # root, 期望输出
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
    ])
