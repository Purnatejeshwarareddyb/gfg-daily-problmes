class Solution:
    def nextLargerElement(self, arr):
        n = len(arr)
        res = [-1] * n
        stack = []

        for i in range(n - 1, -1, -1):
            curr = arr[i]
            while stack and stack[-1] <= curr:
                stack.pop()
            if stack:
                res[i] = stack[-1]
            stack.append(curr)

        return res

# class Solution:
#     def nextLargerElement(self, arr):
#         n = len(arr)
#         res = [-1] * n

#         for i in range(n):
#             for j in range(i + 1, n):
#                 if arr[j] > arr[i]:
#                     res[i] = arr[j]
#                     break

#         return res