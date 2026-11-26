class Solution:
    def canAliceWin(self, n: int) -> bool:
        flag = 0
        for i in range(10, 0, -1):
            if n - i >= 0:
                n -= i
                flag ^= 1
            else:
                break
        
        if flag == 0:
            return False 
        else:
            return True