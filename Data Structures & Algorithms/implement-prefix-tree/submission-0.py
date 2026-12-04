# implement as a dict of dicts

class PrefixTree:

    def __init__(self):
        self.trie = {}
        

    def insert(self, word: str) -> None:
        d = self.trie

        for ch in word:
            if ch not in d:
                d[ch] = {}
            d = d[ch] # if ch is there go inside 
        
        d['.'] = '.' # mark the end of the word else if we dont do this then it could be a prefix or something like earring and ear if we have both wont know when ear ends 


    def search(self, word: str) -> bool:
        d = self.trie

        for ch in word:
            if ch not in d:
                return False
            d = d[ch]
        
        return '.' in d # tells us whether a word is ending or not if we dont do this say we have careful we are searching for car then we just see the prefix and return true but the word isnt present so we need to sear h for the word ending as well
        

    def startsWith(self, prefix: str) -> bool:
        d = self.trie

        for ch in prefix:
            if ch not in d:
                return False
            d = d[ch]
        
        return True
        
        