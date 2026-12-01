class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num = len(nums)
        n = set(nums)
        if num != len(n):
            return True

        return False