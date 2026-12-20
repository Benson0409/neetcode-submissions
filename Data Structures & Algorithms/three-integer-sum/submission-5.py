class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answer = []
        long =len(nums)

        for i in range(long):
            first = nums[i]
            l = i+1
            r = long-1

            if first >0:
                break

            if i > 0 and first == nums[i - 1]:
                continue

            while l < r:
                curr = nums[l] + nums[r]
                if curr < -first:
                    l +=1
                elif curr > -first:
                    r -= 1
                elif curr == -first:
                    answer.append([nums[i],nums[l],nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        l+=1
        return answer