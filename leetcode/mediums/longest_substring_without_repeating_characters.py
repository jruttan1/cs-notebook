class Solution(object):
    def lengthOfLongestSubstring(self, s):
        # 2 pointers, move right pointer down list and add each character to a set tracking the window
        # when right is in set, move left forward until no duplicate is in the set anymore
        # once the duplicate is cleared, add right to the set and then move it forward
        # return length of largest possible set built consecutively

        l, r = 0, 0
        window = set()
        length = 0

        while r < len(s):
            
            while s[r] in window:
                window.remove(s[l])
                l += 1

            window.add(s[r])
            r+=1

            length = max(len(window), length)
        
        return length


        
