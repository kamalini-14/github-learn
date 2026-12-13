class Solution:
    def replaceDigits(self, s: str) -> str:
        i=0
        s=list(s.strip())
        while i<len(s):
            if not (s[i].isdigit()):
                c=ord(s[i])
            else:
                s[i]=chr(c+int(s[i]))
            i+=1
        return "".join(s)