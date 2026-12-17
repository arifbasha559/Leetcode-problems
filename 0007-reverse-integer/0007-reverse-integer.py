class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -(2**31)   # -2147483648
        
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        
        while x != 0:
            digit = x % 10
            x //= 10
            
            # Check for overflow before multiplying rev by 10
            if rev > (INT_MAX - digit) // 10:
                return 0
                
            rev = rev * 10 + digit
            
        result = sign * rev
        return result if INT_MIN <= result <= INT_MAX else 0



            
