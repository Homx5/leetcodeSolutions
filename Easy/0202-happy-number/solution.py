class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        temp = 0
        while n > 9:
            temp = 0
            while n > 0:
                temp = (n % 10)**2 + temp
                n = n // 10
            n = temp
        if n == 1 or n == 7:
            return True
        return False
        
