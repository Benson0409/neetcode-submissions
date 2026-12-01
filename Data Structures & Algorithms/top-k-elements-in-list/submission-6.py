class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = []
        count = {}
        for i in range(len(nums)+1):
            bucket.append([])

        for num in nums:
            count[num] = count.get(num,0)+1
        
        for i,val in count.items():
            bucket[val].append(i)
        
        answer = []
        for i in range(len(nums),0,-1):
            for val in bucket[i]:
                answer.append(val)
                if len(answer) ==k:
                    return answer        