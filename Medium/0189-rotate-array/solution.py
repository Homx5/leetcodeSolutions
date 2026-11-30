class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n < 1 :
            retrn
        k = k % n
        if k == 0:
            return 
        def condition(left,right):
            while left < right:
                nums[right],nums[left]=nums[left],nums[right]
                left += 1
                right -= 1
        
        condition(0,n-1)
        condition(0,k-1)
        condition(k,n-1)
