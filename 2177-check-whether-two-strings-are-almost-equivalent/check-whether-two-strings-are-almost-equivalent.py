class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:

        w1 = collections.Counter(word1)
        w2 = collections.Counter(word2)

        for letter in w1:
            if letter not in w2 and w1[letter] > 3:
                return False
            if letter in w2 and abs(w1[letter] - w2[letter]) > 3:
                return False
        
        for letter in w2:
            if letter not in w1 and w2[letter] > 3:
                return False

        return True
            