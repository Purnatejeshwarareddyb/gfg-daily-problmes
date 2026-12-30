class Solution:
    def rotation(self, n: int) -> list[int]:
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] += 1
            nxt = i + (i & -i)
            if nxt <= n:
                bit[nxt] += bit[i]

        ans = [0] * n
        pos = 0
        highest_bit = 1 << (n.bit_length() - 1)

        for k in range(1, n + 1):
            rem = n - k + 1
            pos = (pos + k) % rem
            target = pos + 1

            idx = 0
            step = highest_bit
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1
            idx += 1

            ans[idx - 1] = k

            i = idx
            while i <= n:
                bit[i] -= 1
                i += i & -i

        return ans