class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        
        res = [1] * len(nums)
        prefix[0] = nums[0]
        suffix[0] = nums[-1]
        for i, num in enumerate(nums[1:], start=1):
            prefix[i] = prefix[i-1] * num
        for i, num in enumerate(reversed(nums[:-1]), start=1):
            suffix[i] = suffix[i-1] * num
        for i, num in enumerate(nums):
            prefix_product = prefix[i-1] if i > 0 else 1
            suffix_product = suffix[len(nums)-i-2] if i < len(nums)-1 else 1

            res[i] = prefix_product * suffix_product
        return res
        