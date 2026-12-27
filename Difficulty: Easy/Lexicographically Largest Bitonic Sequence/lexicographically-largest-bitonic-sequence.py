class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        total_range = r - l + 1
        max_len = 2 * total_range - 1
        if n > max_len or n < 3:
            return [-1]

        # Maximize the first element by making the increasing part as short as possible
        inc_len = max(2, n - total_range + 1)
        dec_len = n - inc_len

        res = []
        # Strictly increasing part ending at r: [r - inc_len + 1, ..., r]
        for x in range(r - inc_len + 1, r + 1):
            res.append(x)

        # Strictly decreasing part after r: [r - 1, r - 2, ..., r - dec_len]
        for k in range(1, dec_len + 1):
            res.append(r - k)

        return res