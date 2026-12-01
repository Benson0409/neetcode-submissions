class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        gap = {}
        for i in range(len(nums)):
            if nums[i] in gap:
                return [gap[nums[i]],i]
            gap[target - nums[i]] = i  