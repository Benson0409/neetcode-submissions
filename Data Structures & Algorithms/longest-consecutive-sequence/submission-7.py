class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        book = set()
        answer = 0
        for num in nums:
            book.add(num)
        for num in nums:
            if num-1 not in book:
                i = 1
                while i < len(book)+1:
                    if num + i not in book:
                        break
                    i+=1
                    continue
                if i > answer:
                    answer = i  
        return answer
                    
                       