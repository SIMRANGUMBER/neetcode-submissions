class Solution:
    def isPalindrome(self, s: str) -> bool:
        str=""
        for c in s:
            if not c.isalnum():
                continue
            str += c.lower() 
        # print(str)
        strLen=len(str)

        i=0
        j=strLen-1

        while(i<j):
            if str[i] != str[j]:
                return False
            i+=1
            j-=1
        return True
    
        