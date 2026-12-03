"""
题目：146. LRU 缓存 (LRUCache)
"""


# ==================== 题目描述 ====================
"""
请你设计并实现一个满足 LRU (最近最少使用) 缓存约束的数据结构。

实现 LRUCache 类：
- LRUCache(int capacity) 以正整数作为容量 capacity 初始化 LRU 缓存
- int get(int key) 如果关键字 key 存在于缓存中，则返回关键字的值，否则返回 -1
- void put(int key, int value) 如果关键字 key 已经存在，则变更其数据值 value ；
  如果不存在，则向缓存中插入该组 key-value。如果插入操作导致关键字数量超过 capacity，
  则应该逐出最久未使用的关键字。

函数 get 和 put 必须以 O(1) 的平均时间复杂度运行。

示例 1：
输入：
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
输出：[null, null, null, 1, null, -1, null, -1, 3, 4]

提示：
1 <= capacity <= 3000
0 <= key <= 10^4
0 <= value <= 10^5
最多调用 2 * 10^5 次 get 和 put
"""


# ==================== 代码实现 ====================
class LRUCache:

    def __init__(self, capacity: int):
        from collections import OrderedDict
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.pop(key)
        else:
            if len(self.cache) == self.capacity:
                self.cache.popitem(last=False)
        self.cache[key] = value


# ==================== 测试用例 ====================
def test_solution():
    # 示例 1
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)           # 容量满，逐出最久未用的 2
    assert lru.get(2) == -1
    lru.put(4, 4)           # 逐出 1
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4

    # 容量 1
    c1 = LRUCache(1)
    c1.put(1, 1)
    assert c1.get(1) == 1
    c1.put(2, 2)
    assert c1.get(1) == -1
    assert c1.get(2) == 2

    # put 已存在的 key：只更新值，不新增条目，且要变为最近使用
    c2 = LRUCache(2)
    c2.put(1, 1)
    c2.put(2, 2)
    c2.put(1, 10)
    assert c2.get(1) == 10
    c2.put(3, 3)            # 此时 2 最久未用，逐出 2 而不是 1
    assert c2.get(2) == -1
    assert c2.get(1) == 10

    # get 命中会刷新最近使用顺序
    c3 = LRUCache(2)
    c3.put(1, 1)
    c3.put(2, 2)
    assert c3.get(1) == 1   # 1 变为最近使用
    c3.put(3, 3)            # 逐出 2
    assert c3.get(2) == -1
    assert c3.get(1) == 1

    # key / value 边界
    c4 = LRUCache(2)
    c4.put(0, 0)
    c4.put(10000, 100000)
    assert c4.get(0) == 0
    assert c4.get(10000) == 100000
    assert c4.get(9999) == -1

    # 连续写入同一批 key，验证不重复计数
    c5 = LRUCache(2)
    for i in range(5):
        c5.put(1, i)
    assert c5.get(1) == 4
    c5.put(2, 2)
    c5.put(3, 3)            # 1 已是最久未用（2 刚写入），逐出 1
    assert c5.get(1) == -1
    assert c5.get(2) == 2

    print('All test cases passed!')


if __name__ == "__main__":
    test_solution()
