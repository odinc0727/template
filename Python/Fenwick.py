class Fenwick:
    """
    树状数组（Binary Indexed Tree）:
    * 下标从 0 开始
    * 查询区间统一为左闭右开
    * 支持 O(n) 线性建树
    * 支持 O(log n) 单点修改、区间查询和倍增查找
    """

    __slots__ = "n", "t"

    def __init__(self, o: int | list[int]) -> None:
        if isinstance(o, int):
            if o < 0:
                raise ValueError("size must be non-negative")

            self.n = o
            self.t = [0] * o
        else:
            self.n = len(o)
            self.t = o.copy()

            # 线性建树
            for i in range(1, self.n + 1):
                j = i + (i & -i)
                if j <= self.n:
                    self.t[j - 1] += self.t[i - 1]

    def __len__(self) -> int:
        return self.n

    def add(self, i: int, delta: int) -> None:
        """
        单点累加
        """
        if not 0 <= i < self.n:
            raise IndexError

        i += 1
        while i <= self.n:
            self.t[i - 1] += delta
            i += i & -i

    def modify(self, i: int, v: int) -> None:
        """
        单点赋值
        """
        self.add(i, v - self.query_point(i))

    def query_prefix(self, i: int) -> int:
        """
        查询前缀和 [0, i)
        """
        if not 0 <= i <= self.n:
            raise IndexError

        res = 0
        while i > 0:
            res += self.t[i - 1]
            i &= i - 1

        return res

    def query_range(self, l: int, r: int) -> int:
        """
        查询区间和 [l, r)
        """
        if not 0 <= l <= r <= self.n:
            raise IndexError

        return self.query_prefix(r) - self.query_prefix(l)

    def query_point(self, i: int) -> int:
        """
        查询单点值
        """
        return self.query_range(i, i + 1)

    def select(self, k: int) -> int:
        """
        查找满足 query_prefix(x) <= k 的最大 x，返回 n 表示整个数组的前缀和都不超过 k

        要求：
            * 当前所有元素均非负，保证前缀和单调不减
            * k 必须非负
        """
        if k < 0:
            raise ValueError("k must be non-negative")

        cur, x = 0, 0
        step = 1 << (self.n.bit_length() - 1) if self.n else 0
        while step:
            if x + step <= self.n and cur + self.t[x + step - 1] <= k:
                x += step
                cur += self.t[x - 1]
            step >>= 1
        return x
