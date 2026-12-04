class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:    # hello
            temp = str(len(s)) + "#" + s    # '5' + '#' + 'hello' -> '5#hello'
            res.append(temp)  # append all s in strs like this

        return "".join(res) 

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j +=1
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        
        return res


