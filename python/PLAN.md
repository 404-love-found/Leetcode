# 面试刷题 + 深度学习 学习计划（每天 1 小时）

## 每天 1 小时怎么分配

| 时间 | 做什么 |
|---|---|
| 10 分钟 | **复习**：不看答案，重写昨天的题 |
| 40 分钟 | **新题**：先自己想 15–20 分钟，想不出来再要提示（不要直接看答案） |
| 10 分钟 | **总结**：写下题型、关键思路、时间/空间复杂度 |

每周安排：周一到周五刷算法；周六学深度学习；周日把本周做错的题重做一遍。

## 算法路线：先刷 Hot 100

顺序和 VS Code 里 labuladong 插件的「Hot 100」题单一样（按 LeetCode 官方「热题 100」的题型分组），共 100 题，从上往下刷。

- 题目文件都在 `leetcode/hot100/`：LeetCode 原版模板 + 题目描述 + 官方示例的本地测试。在插件的 Hot 100 列表里点题目，打开的也是这里的同一个文件。
- 写完直接运行文件就能检测（每个示例打印 ✓ / ✗）；正式提交点 `# @lc code=end` 下面插件的 **Submit**。

| # | 题型 | 题目 |
|---|---|---|
| 1 | 哈希（3） | [1 两数之和](../leetcode/hot100/1.two-sum.py)、[49 字母异位词分组](../leetcode/hot100/49.group-anagrams.py)、[128 最长连续序列](../leetcode/hot100/128.longest-consecutive-sequence.py) |
| 2 | 双指针（4） | [283 移动零](../leetcode/hot100/283.move-zeroes.py)、[11 盛最多水的容器](../leetcode/hot100/11.container-with-most-water.py)、[15 三数之和](../leetcode/hot100/15.3-sum.py)、[42 接雨水](../leetcode/hot100/42.trapping-rain-water.py) |
| 3 | 滑动窗口（2） | [3 无重复字符的最长子串](../leetcode/hot100/3.longest-substring-without-repeating-characters.py)、[438 找到字符串中所有字母异位词](../leetcode/hot100/438.find-all-anagrams-in-a-string.py) |
| 4 | 子串（3） | [560 和为 K 的子数组](../leetcode/hot100/560.subarray-sum-equals-k.py)、[239 滑动窗口最大值](../leetcode/hot100/239.sliding-window-maximum.py)、[76 最小覆盖子串](../leetcode/hot100/76.minimum-window-substring.py) |
| 5 | 普通数组（5） | [53 最大子数组和](../leetcode/hot100/53.maximum-subarray.py)、[56 合并区间](../leetcode/hot100/56.merge-intervals.py)、[189 轮转数组](../leetcode/hot100/189.rotate-array.py)、[238 除了自身以外数组的乘积](../leetcode/hot100/238.product-of-array-except-self.py)、[41 缺失的第一个正数](../leetcode/hot100/41.first-missing-positive.py) |
| 6 | 矩阵（4） | [73 矩阵置零](../leetcode/hot100/73.set-matrix-zeroes.py)、[54 螺旋矩阵](../leetcode/hot100/54.spiral-matrix.py)、[48 旋转图像](../leetcode/hot100/48.rotate-image.py)、[240 搜索二维矩阵 II](../leetcode/hot100/240.search-a-2-d-matrix-ii.py) |
| 7 | 链表（14） | [160 相交链表](../leetcode/hot100/160.intersection-of-two-linked-lists.py)、[206 反转链表](../leetcode/hot100/206.reverse-linked-list.py)、[234 回文链表](../leetcode/hot100/234.palindrome-linked-list.py)、[141 环形链表](../leetcode/hot100/141.linked-list-cycle.py)、[142 环形链表 II](../leetcode/hot100/142.linked-list-cycle-ii.py)、[21 合并两个有序链表](../leetcode/hot100/21.merge-two-sorted-lists.py)、[2 两数相加](../leetcode/hot100/2.add-two-numbers.py)、[19 删除链表的倒数第 N 个结点](../leetcode/hot100/19.remove-nth-node-from-end-of-list.py)、[24 两两交换链表中的节点](../leetcode/hot100/24.swap-nodes-in-pairs.py)、[25 K 个一组翻转链表](../leetcode/hot100/25.reverse-nodes-in-k-group.py)、[138 随机链表的复制](../leetcode/hot100/138.copy-list-with-random-pointer.py)、[148 排序链表](../leetcode/hot100/148.sort-list.py)、[23 合并 K 个升序链表](../leetcode/hot100/23.merge-k-sorted-lists.py)、[146 LRU 缓存](../leetcode/hot100/146.lru-cache.py) |
| 8 | 二叉树（15） | [94 二叉树的中序遍历](../leetcode/hot100/94.binary-tree-inorder-traversal.py)、[104 二叉树的最大深度](../leetcode/hot100/104.maximum-depth-of-binary-tree.py)、[226 翻转二叉树](../leetcode/hot100/226.invert-binary-tree.py)、[101 对称二叉树](../leetcode/hot100/101.symmetric-tree.py)、[543 二叉树的直径](../leetcode/hot100/543.diameter-of-binary-tree.py)、[102 二叉树的层序遍历](../leetcode/hot100/102.binary-tree-level-order-traversal.py)、[108 将有序数组转换为二叉搜索树](../leetcode/hot100/108.convert-sorted-array-to-binary-search-tree.py)、[98 验证二叉搜索树](../leetcode/hot100/98.validate-binary-search-tree.py)、[230 二叉搜索树中第 K 小的元素](../leetcode/hot100/230.kth-smallest-element-in-a-bst.py)、[199 二叉树的右视图](../leetcode/hot100/199.binary-tree-right-side-view.py)、[114 二叉树展开为链表](../leetcode/hot100/114.flatten-binary-tree-to-linked-list.py)、[105 从前序与中序遍历序列构造二叉树](../leetcode/hot100/105.construct-binary-tree-from-preorder-and-inorder-traversal.py)、[437 路径总和 III](../leetcode/hot100/437.path-sum-iii.py)、[236 二叉树的最近公共祖先](../leetcode/hot100/236.lowest-common-ancestor-of-a-binary-tree.py)、[124 二叉树中的最大路径和](../leetcode/hot100/124.binary-tree-maximum-path-sum.py) |
| 9 | 图论（4） | [200 岛屿数量](../leetcode/hot100/200.number-of-islands.py)、[994 腐烂的橘子](../leetcode/hot100/994.rotting-oranges.py)、[207 课程表](../leetcode/hot100/207.course-schedule.py)、[208 实现 Trie (前缀树)](../leetcode/hot100/208.implement-trie-prefix-tree.py) |
| 10 | 回溯（8） | [46 全排列](../leetcode/hot100/46.permutations.py)、[78 子集](../leetcode/hot100/78.subsets.py)、[17 电话号码的字母组合](../leetcode/hot100/17.letter-combinations-of-a-phone-number.py)、[39 组合总和](../leetcode/hot100/39.combination-sum.py)、[22 括号生成](../leetcode/hot100/22.generate-parentheses.py)、[79 单词搜索](../leetcode/hot100/79.word-search.py)、[131 分割回文串](../leetcode/hot100/131.palindrome-partitioning.py)、[51 N 皇后](../leetcode/hot100/51.n-queens.py) |
| 11 | 二分查找（6） | [35 搜索插入位置](../leetcode/hot100/35.search-insert-position.py)、[74 搜索二维矩阵](../leetcode/hot100/74.search-a-2-d-matrix.py)、[34 在排序数组中查找元素的第一个和最后一个位置](../leetcode/hot100/34.find-first-and-last-position-of-element-in-sorted-array.py)、[33 搜索旋转排序数组](../leetcode/hot100/33.search-in-rotated-sorted-array.py)、[153 寻找旋转排序数组中的最小值](../leetcode/hot100/153.find-minimum-in-rotated-sorted-array.py)、[4 寻找两个正序数组的中位数](../leetcode/hot100/4.median-of-two-sorted-arrays.py) |
| 12 | 栈（5） | [20 有效的括号](../leetcode/hot100/20.valid-parentheses.py)、[155 最小栈](../leetcode/hot100/155.min-stack.py)、[394 字符串解码](../leetcode/hot100/394.decode-string.py)、[739 每日温度](../leetcode/hot100/739.daily-temperatures.py)、[84 柱状图中最大的矩形](../leetcode/hot100/84.largest-rectangle-in-histogram.py) |
| 13 | 堆（3） | [215 数组中的第K个最大元素](../leetcode/hot100/215.kth-largest-element-in-an-array.py)、[347 前 K 个高频元素](../leetcode/hot100/347.top-k-frequent-elements.py)、[295 数据流的中位数](../leetcode/hot100/295.find-median-from-data-stream.py) |
| 14 | 贪心算法（4） | [121 买卖股票的最佳时机](../leetcode/hot100/121.best-time-to-buy-and-sell-stock.py)、[55 跳跃游戏](../leetcode/hot100/55.jump-game.py)、[45 跳跃游戏 II](../leetcode/hot100/45.jump-game-ii.py)、[763 划分字母区间](../leetcode/hot100/763.partition-labels.py) |
| 15 | 动态规划（10） | [70 爬楼梯](../leetcode/hot100/70.climbing-stairs.py)、[118 杨辉三角](../leetcode/hot100/118.pascals-triangle.py)、[198 打家劫舍](../leetcode/hot100/198.house-robber.py)、[279 完全平方数](../leetcode/hot100/279.perfect-squares.py)、[322 零钱兑换](../leetcode/hot100/322.coin-change.py)、[139 单词拆分](../leetcode/hot100/139.word-break.py)、[300 最长递增子序列](../leetcode/hot100/300.longest-increasing-subsequence.py)、[152 乘积最大子数组](../leetcode/hot100/152.maximum-product-subarray.py)、[416 分割等和子集](../leetcode/hot100/416.partition-equal-subset-sum.py)、[32 最长有效括号](../leetcode/hot100/32.longest-valid-parentheses.py) |
| 16 | 多维动态规划（5） | [62 不同路径](../leetcode/hot100/62.unique-paths.py)、[64 最小路径和](../leetcode/hot100/64.minimum-path-sum.py)、[5 最长回文子串](../leetcode/hot100/5.longest-palindromic-substring.py)、[1143 最长公共子序列](../leetcode/hot100/1143.longest-common-subsequence.py)、[72 编辑距离](../leetcode/hot100/72.edit-distance.py) |
| 17 | 技巧（5） | [136 只出现一次的数字](../leetcode/hot100/136.single-number.py)、[169 多数元素](../leetcode/hot100/169.majority-element.py)、[75 颜色分类](../leetcode/hot100/75.sort-colors.py)、[31 下一个排列](../leetcode/hot100/31.next-permutation.py)、[287 寻找重复数](../leetcode/hot100/287.find-the-duplicate-number.py) |

## 深度学习路线（每周六）

1. 前向传播改成矩阵写法（`W @ x + b`），理解张量的形状（shape）
2. 损失函数 + 梯度下降，手推反向传播
3. 用 numpy 从零写一个两层 MLP，并完成训练
4. PyTorch 基础：tensor、autograd、`nn.Module`、训练循环
5. CNN（卷积、池化），在 MNIST 上实践
6. RNN / LSTM → Attention → Transformer
7. 面试高频概念：过拟合、正则化、Dropout、BatchNorm、优化器（SGD / Momentum / Adam）、梯度消失与梯度爆炸

## 进度记录

| 日期 | 题目 | 是否独立完成 | 备注 |
|---|---|---|---|
|  |  |  |  |
