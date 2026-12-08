class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res=[]
        def solve(curr,index):
            if (index==len(s)):
                res.append(curr)
                return 
            ch=s[index]
            if ch.isdigit():
                solve(curr+ch,index+1)
            else:
                solve(curr+ch.lower(),index+1)
                solve(curr+ch.upper(),index+1)
        solve("",0)
        return res