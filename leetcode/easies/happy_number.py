class Solution(object):
    def isHappy(self, n):
        # a number n is happy if you can replace is with the sum of its digits squared, and repeat until the result is 0

        seen = set()

        while n not in seen:
            
            seen.add(n)

            if n == 1:
                return True

            summed = 0
            for digit in str(n):
                summed += int(digit)**2
            n = summed

        return False
            

        
            
        
