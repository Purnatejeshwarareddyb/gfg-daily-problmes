class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def sum_subarray_mins() -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                cur = arr[i] if i < n else float("-inf")
                while stack and arr[stack[-1]] >= cur:
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += arr[mid] * left * right
                stack.append(i)
            return total

        def sum_subarray_maxs() -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                cur = arr[i] if i < n else float("inf")
                while stack and arr[stack[-1]] <= cur:
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += arr[mid] * left * right
                stack.append(i)
            return total

        return sum_subarray_maxs() - sum_subarray_mins()