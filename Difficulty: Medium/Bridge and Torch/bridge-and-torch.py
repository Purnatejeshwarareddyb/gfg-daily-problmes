class Solution:
    def minTime(self, times: list[int]) -> int:
        n = len(times)
        if n == 0:
            return 0
        times.sort()
        if n == 1:
            return times[0]
        if n == 2:
            return times[1]
        if n == 3:
            return times[0] + times[1] + times[2]

        total = 0
        i = n - 1
        while i >= 3:
            # Strategy 1: fastest and second fastest take torch back; two slowest cross; second fastest brings back
            opt1 = times[1] + times[0] + times[i] + times[1]
            # Strategy 2: fastest brings slowest and second-slowest across individually
            opt2 = times[i] + times[0] + times[i - 1] + times[0]
            total += min(opt1, opt2)
            i -= 2

        if i == 2:
            total += times[1] + times[0] + times[2]
        elif i == 1:
            total += times[1]
        elif i == 0:
            total += times[0]

        return total