class Solution:

    def encode(self, strs: List[str]) -> str:
        string = []
        for s in strs:
            string.append(f"{len(s)}#{s}")
        return "".join(string)
        
    def decode(self, s: str) -> List[str]:
        answer = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])

            word = s[j+1:j+1+length]
            answer.append(word)
            i = j+length+1
        return answer


