MOD = 10**9 + 7


class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        k = len(arr)
        if n < k:
            return arr[n] % MOD

        f = [x % MOD for x in arr]
        cur_prod = 1
        for x in f:
            cur_prod = (cur_prod * x) % MOD
        f.append(cur_prod)

        for i in range(k + 1, n + 1):
            prev = f[i - 1]
            drop = f[i - k - 1]
            if drop % MOD != 0:
                ratio = (prev * pow(drop, MOD - 2, MOD)) % MOD
                f.append((prev * ratio) % MOD)
            else:
                prod = 1
                for j in range(i - k, i):
                    prod = (prod * f[j]) % MOD
                f.append(prod)

        return f[n] % MOD