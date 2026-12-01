class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            current = target - nums[i]
            if current in nums[i+1:]:
                return [i,nums.index(current,i+1)]