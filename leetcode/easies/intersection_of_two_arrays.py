class Solution(object):
    def intersection(self, nums1, nums2):
        # inputs: 2 unsorted arrays of any integers
        # return an array holding elements in both lists

        set1 = set(nums1)
        intersection = set()

        for num in nums2:
            if num in set1:
                intersection.add(num)
        
        return list(intersection)
