class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        book = set(nums)
        answer = 0
        
        for num in book:
            if num-1 not in book:
                i = 1
                while  num + i in book:
                    i+=1
                    continue
                answer = max(answer,i)
        return answer
                    
                       