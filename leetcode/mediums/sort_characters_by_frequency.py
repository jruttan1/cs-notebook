from collections import Counter

class Solution(object):
    def frequencySort(self, s):
        counts = Counter(s)

        sorted_letters = sorted(counts, key = lambda k: counts[k], reverse = True)

        res = ''
        
        for letter in sorted_letters:
            res += letter * counts[letter]

        return res

        
