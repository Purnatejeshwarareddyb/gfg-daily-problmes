from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        dq = deque()
        for x in arr:
            if not dq or x >= dq[0]:
                dq.appendleft(x)
            else:
                dq.append(x)
        return list(dq)