from collections import Counter

class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        
        magazine_count = Counter(magazine)
        ransomNote_count = Counter(ransomNote)

        for letter, count in ransomNote_count.items():
            if count > magazine_count[letter]:
                return False
        
        return True
        
