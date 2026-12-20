class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        currSum = 0
        prefixSum = {0:1} #base case
        for n in nums:
            currSum += n
            # sum of subarray to the left that should be removed
            diff = currSum - k
            res += prefixSum.get(diff, 0)
            # increment instance count of subarray sum
            prefixSum[currSum] = prefixSum.get(currSum, 0) + 1
        return res