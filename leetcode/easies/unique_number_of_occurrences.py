from collections import Counter

class Solution(object):
    def uniqueOccurrences(self, arr):

        num_count = Counter(arr)

        counts = set(num_count.values())

        return len(counts) == len(num_count)
            
