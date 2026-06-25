# N-Digit Numbers with Increasing Digits
class Solution:
    def increasingNumbers(self, n):
        # code here
        if n==1:
            return list(range (10))
        if n>9:
            return []
        
        ans = []
        
        def track(length, last_digit, num):
            if length == n:
                ans.append(num)
                return
            for d in range(last_digit+1, 10):
                track(length+1, d, num * 10+d)
        
        for first in range(1,10):
            track(1, first, first)
        
        return ans
