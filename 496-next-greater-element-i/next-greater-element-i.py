class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        stack = []
        nge = {}

        for num in nums2:
            while stack and num > stack[-1]:
                nge[stack.pop()] = num

            stack.append(num)

        ans = []

        for num in nums1:
            ans.append(nge.get(num, -1))

        return ans