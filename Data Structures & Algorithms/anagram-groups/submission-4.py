class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]
        
        answer = []
        dic = defaultdict(list)

        for i,char in enumerate(strs):
            dic["".join(sorted(char))].append(i)

        for val in dic.values():
            tempory = []
            for i in val:
                tempory.append(strs[i])
            answer.append(tempory)

        return answer

        
        


        
        