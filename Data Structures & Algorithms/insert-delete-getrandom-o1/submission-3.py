class RandomizedSet:

    def __init__(self):
        self.numList = []
        self.numMap = {}
        

    def insert(self, val: int) -> bool:
        if val not in self.numMap:
            self.numMap[val] = len(self.numList)
            self.numList.append(val)
            return True
        
        return False
        

    def remove(self, val: int) -> bool:
        if val in self.numMap:
            idx = self.numMap[val]
            last_val = self.numList[-1]
            self.numList[idx] = last_val
            self.numMap[last_val] = idx
            self.numList.pop()
            del self.numMap[val]
            return True

        return False
        

    def getRandom(self) -> int:
        return random.choice(self.numList)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()