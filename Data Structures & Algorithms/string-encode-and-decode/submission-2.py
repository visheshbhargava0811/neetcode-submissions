class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            temp_s = str(len(s)) + '#' + s
            res += temp_s
        
        return res



    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0

        while i < len(s):
            num = 0
            while s[i] != "#":
                num = (10 * num) + int(s[i])
                i +=1
            i +=1 # skip the '#' sign 
            temp = s[i: i + num]
            ans.append(temp)
            i += num
            
        return ans
            



    
    '''

    Encode :

    strs = ["Hello","World"]
    
    s = Hello
    len(s) = 5
    temp = "5" + "#" + "Hello"
    res = "" + "5#Hello" = "5#Hello"
    s = World
    len(s) = 5
    temp = "5" + "#" + "World"
    res = "5#Hello" + "5#World" = "5#Hello5#World"

    Decode:

    "5#Hello5#World"
    i 

    "5#Hello5#World". num = 5
      i

    "5#Hello5#World". num = 5 , skip the hashtag
       i
    
    temp = res[i:i +num]
    temp = "Hello"
    i += num
    ans.append(temp)

    ans = ["Hello"]

    "5#Hello5#World"
            i
    
    "5#Hello5#World" num = 5 
             i
    
    "5#Hello5#World" num = 5  , skip the hashtag
              i
    
    temp = res[i:i +num]
    temp = "World"
    i += num
    ans.append(temp)

    ans = ["Hello" , "World"]



    






    '''
