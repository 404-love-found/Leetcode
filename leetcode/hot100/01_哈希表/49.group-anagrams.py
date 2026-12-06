#
# @lc app=leetcode id=49 lang=python3
# @lcpr version=30404
#
# [49] Group Anagrams
#

# @lcpr-template-start
from lctest import *  # 本地运行用（LeetCode 自带的库、ListNode/TreeNode、run_tests），不会被提交
# @lcpr-template-end
# @lc code=start
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            group[key].append(word)
        return list(group.values())


        
        
# @lc code=end

r"""
Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

**Example 1:**

**Input:** strs = \["eat","tea","tan","ate","nat","bat"\]

**Output:** \[\["bat"\],\["nat","tan"\],\["ate","eat","tea"\]\]

**Explanation:**

-   There is no string in strs that can be rearranged to form `"bat"`.
-   The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
-   The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

**Example 2:**

**Input:** strs = \[""\]

**Output:** \[\[""\]\]

**Example 3:**

**Input:** strs = \["a"\]

**Output:** \[\["a"\]\]

**Constraints:**

-   `1 <= strs.length <= 10^4`
-   `0 <= strs[i].length <= 100`
-   `strs[i]` consists of lowercase English letters.
"""



#
# @lcpr case=start
# ["eat","tea","tan","ate","nat","bat"]\n
# @lcpr case=end

# @lcpr case=start
# [""]\n
# @lcpr case=end

# @lcpr case=start
# ["a"]\n
# @lcpr case=end

#

if __name__ == "__main__":
    # 直接运行本文件：用 LeetCode 官方示例检测上面的代码（可以照着格式自己加用例）
    run_tests(Solution().groupAnagrams, [
        # strs, 期望输出
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
    ], any_order="nested")  # 题目说可以按任意顺序返回（每组里面的顺序也不限），比较时不看顺序
