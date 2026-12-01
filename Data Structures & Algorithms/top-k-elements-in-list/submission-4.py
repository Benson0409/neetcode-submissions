class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        answer = {}
        for num in nums:
            answer[num] = answer.get(num,0)+1
        
        return sorted(answer,key = answer.get,reverse = True)[:k]
