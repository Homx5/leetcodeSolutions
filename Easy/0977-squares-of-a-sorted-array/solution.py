class Solution(object):
    def sortedSquares(self, nums):

        result = [n*n for n in nums]
        return sorted(result)
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
