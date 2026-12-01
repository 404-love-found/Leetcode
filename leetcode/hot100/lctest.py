"""
lctest —— 在本地运行、检测 LeetCode 模板文件的小工具（不用改它，也不会被提交到 LeetCode）。

每道题文件里 @lcpr-template 区域的 from lctest import * 会提供：
  1. LeetCode 环境里默认就能直接用的东西：List、Optional、Counter、defaultdict、deque、
     heappush / heappop、bisect_left、inf、cache …… 所以本地和 LeetCode 一样，不写 import 也能用；
  2. 题目里用到的数据结构：ListNode（链表）、TreeNode（二叉树）、Node（138 题）；
  3. run_tests()：用题目的官方示例检测你的代码。直接运行题目文件，每个用例打印 ✓ 或 ✗。
"""
from typing import *  # noqa: F401,F403
from collections import *  # noqa: F401,F403  放在 typing 后面，Counter 等用 collections 里真正的类
from itertools import *  # noqa: F401,F403
from functools import *  # noqa: F401,F403
from heapq import *  # noqa: F401,F403
from bisect import *  # noqa: F401,F403
from math import *  # noqa: F401,F403
from string import *  # noqa: F401,F403
import bisect, collections, functools, heapq, itertools, math, operator, random, re, string, sys, typing  # noqa: E401,F401

import copy as _copy
import inspect as _inspect
import os as _os
import traceback as _traceback


# ======================= 题目里的数据结构（定义和 LeetCode 一样） =======================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return "ListNode" + _short(_linked_to_list(self), 200)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return "TreeNode" + _short(_tree_to_list(self), 200)


class Node:  # 138. 随机链表的复制
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random

    def __repr__(self):
        return "Node" + _short(_random_to_list(self), 200)


# ======================= run_tests：用示例检测代码 =======================

def run_tests(target, cases, *, any_order=False, cycle=False, intersect=False, judge=None):
    """用示例检测代码，每个用例打印 ✓ / ✗。

    target：Solution().方法名；设计题（如 146 LRU 缓存）直接传类名，如 LRUCache。
    cases ：[(参数1, 参数2, ..., 期望输出), ...]，写法和题目 Example 里的 Input / Output 一样
            （链表、二叉树也直接写成列表，比如 [1, 2, 3]、[3, 9, 20, None, None, 15, 7]）。
    其他参数由生成的文件自动填好：any_order=True 表示题目允许按任意顺序返回。
    """
    if _inspect.isclass(target):
        results = [_run_design(target, case) for case in cases]
    else:
        results = [_run_case(target, case, any_order, cycle, intersect, judge) for case in cases]
    passed = sum(results)
    print()
    if passed == len(results):
        print(f"全部通过！{passed}/{len(results)}（本地只测官方示例，正式判题请点插件的 Submit）")
    else:
        print(f"通过 {passed}/{len(results)}，看上面打 ✗ 的用例")
    return passed == len(results)


_MISSING = object()


def _run_case(target, case, any_order, cycle, intersect, judge):
    func = getattr(target, "__func__", target)
    owner = getattr(target, "__self__", None)
    name = func.__name__
    hints = _annotations(func)
    params = list(_inspect.signature(target).parameters)
    kinds = [_kind(hints.get(p, _MISSING)) for p in params]
    ret_kind = _kind(hints.get("return", _MISSING))
    *raw_args, expected = case
    shown = f"{name}({', '.join(_short(a) for a in raw_args)})"
    try:
        args, ctx = _build_args(raw_args, kinds, cycle, intersect)
        method = getattr(type(owner)(), name) if owner is not None else target  # 和 LeetCode 一样，每个用例新建一个 Solution
        result = method(*args)
        got, hint, fatal = _to_plain(result, ret_kind, args, kinds, expected, ctx, cycle, intersect)
        ok, why = _verdict(got, expected, raw_args, result, any_order, judge)
        if fatal:  # 比如 138 没有深拷贝：LeetCode 也判错
            ok, why = False, hint
        elif not ok and hint:  # 提示只在答案不对时显示
            why = why or hint
    except Exception:
        print(f"✗ {shown} 运行出错：")
        print(_error_text())
        return False
    if ok:
        print(f"✓ {shown} -> {_short(got)}")
        return True
    print(f"✗ {shown} -> {_short(got)}，期望 {_short(expected)}" + (f"（{why}）" if why else ""))
    return False


def _run_design(cls, case):
    ops, arg_lists, expected = case
    outputs, obj, step = [], None, ""
    try:
        for op, a in zip(ops, arg_lists):
            step = f"{op}({', '.join(_short(x) for x in a)})"
            if obj is None:
                obj = cls(*a)
                outputs.append(None)
            else:
                outputs.append(getattr(obj, op)(*a))
    except Exception:
        print(f"✗ {cls.__name__} 第 {len(outputs) + 1} 步 {step} 运行出错：")
        print(_error_text())
        return False
    # 期望是 None 的步骤（构造函数、没有返回值的方法）不比较返回值，和 LeetCode 一样
    wrong = [i for i, (x, y) in enumerate(zip(outputs, expected)) if y is not None and not _equal(x, y)]
    if len(outputs) == len(expected) and not wrong:
        print(f"✓ {cls.__name__}：{len(ops)} 步操作 -> {_short([None if y is None else x for x, y in zip(outputs, expected)], 200)}")
        return True
    i = wrong[0] if wrong else min(len(outputs), len(expected))
    if i < len(ops):
        a = ", ".join(_short(x) for x in arg_lists[i])
        got = outputs[i] if i < len(outputs) else "（没有输出）"
        want = expected[i] if i < len(expected) else "（没有期望值）"
        print(f"✗ {cls.__name__} 第 {i + 1} 步 {ops[i]}({a}) 返回 {_short(got)}，期望 {_short(want)}")
    print(f"   期望的输出：{_short(expected, 200)}")
    return False


# ---------- 参数和返回值的转换（链表、二叉树 <-> 列表） ----------

def _annotations(func):
    try:
        return typing.get_type_hints(func)
    except Exception:
        return dict(getattr(func, "__annotations__", None) or {})


def _kind(annotation):
    if annotation is _MISSING:
        return "?"
    if annotation is None or annotation is type(None):
        return "none"
    text = (annotation if isinstance(annotation, str) else repr(annotation)).strip("'\" ")
    if text in ("None", "NoneType"):
        return "none"
    if "ListNode" in text:
        return "ListNode[]" if re.match(r"(typing\.)?[Ll]ist\[", text) else "ListNode"
    if "TreeNode" in text:
        return "TreeNode"
    if re.search(r"\bNode\b", text):
        return "Node"
    return ""


def _build_args(raw_args, kinds, cycle, intersect):
    raw_args = _copy.deepcopy(list(raw_args))
    ctx = {}
    if cycle:  # 141 / 142：输入是 (链表的值, pos)，pos 是尾节点连到的下标
        values, pos = raw_args
        head = _linked_from_list(values)
        nodes = _nodes_of(head)
        if pos >= 0 and nodes:
            nodes[-1].next = nodes[pos]
        ctx["nodes"] = nodes
        return [head], ctx
    if intersect:  # 160：输入是 (intersectVal, listA, listB, skipA, skipB)
        val, list_a, list_b, skip_a, skip_b = raw_args
        head_a = _linked_from_list(list_a)
        if val == 0:  # 不相交
            return [head_a, _linked_from_list(list_b)], ctx
        shared = _nodes_of(head_a)[skip_a]
        head_b = _linked_from_list(list_b[:skip_b])
        if head_b is None:
            head_b = shared
        else:
            _nodes_of(head_b)[-1].next = shared
        return [head_a, head_b], ctx
    args, first_tree = [], None
    for value, kind in zip(raw_args, kinds):
        if kind == "ListNode":
            args.append(_linked_from_list(value or []))
        elif kind == "ListNode[]":
            args.append([_linked_from_list(v or []) for v in value])
        elif kind == "TreeNode" and (isinstance(value, list) or value is None):
            node = _tree_from_list(value or [])
            if first_tree is None:
                first_tree = node
            args.append(node)
        elif kind == "TreeNode":  # 236：p、q 写的是节点的值，到树里找到这个节点
            args.append(_find_tree_node(first_tree, value))
        elif kind == "Node":  # 138
            head, nodes = _random_from_list(value)
            ctx["originals"] = {id(n) for n in nodes}
            args.append(head)
        else:
            args.append(value)
    return args, ctx


def _to_plain(result, ret_kind, args, kinds, expected, ctx, cycle, intersect):
    """把返回值转换成可以和「期望输出」比较的普通值。返回 (值, 提示, 提示是否直接判错)。"""
    if cycle and not isinstance(result, bool):  # 142：返回入环节点 -> 转成它的下标
        if result is None:
            return -1, "", False
        for i, n in enumerate(ctx["nodes"]):
            if n is result:
                return i, "", False
        return "（不是原链表里的节点）", "要返回原链表里的节点", True
    if intersect:  # 160：返回相交节点 -> 转成它的值
        return (None if result is None else result.val), "", False
    if ret_kind == "none" or (ret_kind == "?" and result is None and args and isinstance(expected, list)):
        # 原地修改的题：和 LeetCode 一样，不看返回值，只看第 1 个参数被改成了什么
        hint = "题目要求原地修改参数、不用 return" if result is not None else ""
        return _plain(args[0], kinds[0], expected), hint, False
    if ret_kind == "Node" and result is not None:
        originals = ctx.get("originals", set())
        if any(id(n) in originals for n in _nodes_of(result)) or any(
                n.random is not None and id(n.random) in originals for n in _nodes_of(result)):
            return _plain(result, ret_kind, expected), "要返回新建的节点（深拷贝），不能用原链表里的节点", True
    return _plain(result, ret_kind, expected), "", False


def _plain(value, kind, expected):
    if kind == "ListNode" or isinstance(value, ListNode):
        return _linked_to_list(value)
    if kind == "TreeNode" or isinstance(value, TreeNode):
        if isinstance(expected, int) and not isinstance(expected, bool):  # 236：期望写的是节点的值
            return None if value is None else value.val
        return _tree_to_list(value)
    if kind == "Node" or isinstance(value, Node):
        return _random_to_list(value)
    return value


def _verdict(got, expected, raw_args, result, any_order, judge):
    if judge == "balanced_bst":  # 108：答案不唯一，检查「高度平衡」+「中序遍历等于 nums」
        if not _inorder(result) == list(raw_args[0]):
            return False, "中序遍历不等于 nums，不是由 nums 构成的二叉搜索树"
        if _height(result) < 0:
            return False, "不是高度平衡的"
        return True, ""
    if judge == "palindrome":  # 5：答案不唯一，检查「是回文」+「是 s 的子串」+「长度最长」
        s = raw_args[0]
        if not (isinstance(got, str) and got in s and got == got[::-1]):
            return False, "不是 s 里的回文子串"
        if len(got) != len(expected):
            return False, "不是最长的"
        return True, ""
    if any_order:
        try:
            if any_order == "nested":
                return _equal(sorted(sorted(x) for x in got), sorted(sorted(x) for x in expected)), ""
            return _equal(sorted(got), sorted(expected)), ""
        except TypeError:
            pass
    return _equal(got, expected), ""


def _equal(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, float) or isinstance(b, float):
        return (isinstance(a, (int, float)) and isinstance(b, (int, float))
                and math.isclose(a, b, rel_tol=1e-5, abs_tol=1e-5))
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_equal(x, y) for x, y in zip(a, b))
    return a == b


# ---------- 链表 / 二叉树 工具 ----------

def _linked_from_list(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def _nodes_of(head):
    nodes, seen = [], set()
    while head is not None and id(head) not in seen:
        seen.add(id(head))
        nodes.append(head)
        head = head.next
    return nodes


def _linked_to_list(head):
    out, seen = [], set()
    while head is not None:
        if id(head) in seen:
            out.append("…有环")
            break
        seen.add(id(head))
        out.append(head.val)
        head = head.next
    return out


def _tree_from_list(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = collections.deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def _tree_to_list(root):
    out, queue, seen = [], collections.deque([root]), set()
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        if id(node) in seen:
            out.append("…有环")
            break
        seen.add(id(node))
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def _find_tree_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is not None:
            if node.val == val:
                return node
            stack += [node.left, node.right]
    return None


def _inorder(root):
    out, stack, node, seen = [], [], root, set()
    while stack or node is not None:
        while node is not None:
            if id(node) in seen:
                return ["…有环"]
            seen.add(id(node))
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out


def _height(root):  # 不平衡时返回 -1
    if root is None:
        return 0
    left, right = _height(root.left), _height(root.right)
    if left < 0 or right < 0 or abs(left - right) > 1:
        return -1
    return max(left, right) + 1


def _random_from_list(pairs):
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = None if r is None else nodes[r]
    return (nodes[0] if nodes else None), nodes


def _random_to_list(head):
    nodes = _nodes_of(head)
    index = {id(n): i for i, n in enumerate(nodes)}
    return [[n.val, None if n.random is None else index.get(id(n.random), "?")] for n in nodes]


# ---------- 输出 ----------

def _short(value, limit=120):
    text = repr(value)
    return text if len(text) <= limit else text[:limit - 1] + "…"


def _error_text():
    etype, err, tb = sys.exc_info()
    frames = [f for f in _traceback.extract_tb(tb) if _os.path.basename(f.filename) != "lctest.py"]
    lines = [f"    {_os.path.basename(f.filename)} 第 {f.lineno} 行：{f.line}" for f in frames[-3:]]
    return "\n".join(lines + [f"    {etype.__name__}: {err}"])
