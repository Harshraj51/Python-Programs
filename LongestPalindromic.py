s= "cbbd"
def longestPalindrome(s):
   start = 0
   maxLength = 1
   for i in range(1, len(s)):
        low = i - 1
        high = i
        while low >= 0 and high < len(s) and s[low] == s[high]:
             if high - low + 1 > maxLength:
                start = low
                maxLength = high - low + 1
             low -= 1
             high += 1
        low = i - 1
        high = i + 1
        while low >= 0 and high < len(s) and s[low] == s[high]:
             if high - low + 1 > maxLength:
                start = low
                maxLength = high - low + 1
             low -= 1
             high += 1
        
             
   return s[start:start + maxLength]
        
    
        
print(longestPalindrome(s))

