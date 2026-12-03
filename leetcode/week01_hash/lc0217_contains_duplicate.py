"""
LeetCode 217. 存在重复元素 (Contains Duplicate)  https://leetcode.cn/problems/contains-duplicate/

给定整数数组 nums，如果有任何一个值出现至少两次，返回 True；所有元素都不同，返回 False。
    nums = [1, 2, 3, 1]  ->  True
    nums = [1, 2, 3, 4]  ->  False

步骤：
    1. 在 containsDuplicate 里用 set 写，运行通过
    2. 把 class Solution 整段复制到力扣提交

复杂度（自己填）：
    时间 O(?)  空间 O(?)
"""
from typing import List  # 力扣已自动导入，提交时不用复制这一行


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        pass


# ---------------- 测试代码，不用改 ----------------
if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([5], False),
        ([-1, 0, -1], True),
    ]
    passed = 0
    for nums, expected in tests:
        result = Solution().containsDuplicate(nums)
        ok = result is expected
        passed += ok
        print(f"nums={nums} -> {result}  {'✓' if ok else '✗ 期望 ' + str(expected)}")
    print("全部通过！" if passed == len(tests) else f"通过 {passed}/{len(tests)}")
