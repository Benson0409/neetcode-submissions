class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # if len(strs) <= 1:
        #     return [strs]
        dic = defaultdict(list)

        for s in strs:
            key = "".join(sorted(s))
            dic[key].append(s)

        return list(dic.values())

        
        


        
        