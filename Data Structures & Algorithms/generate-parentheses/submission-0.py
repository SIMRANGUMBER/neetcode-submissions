class Solution:
    def solve(self,idx,total,brackets,result):
        if idx >= len(brackets):
            if total ==0:
                result.append("".join(brackets))
            return

            
        if total > len(brackets)//2:
            return
        if total < 0:
            return
        brackets[idx]="("
        self.solve(idx+1,total+1,brackets,result)
        brackets[idx]=")"
        self.solve(idx+1,total-1,brackets,result)

    def generateParenthesis(self, n: int) -> List[str]:
        total=0
        brackets=[""]*(n*2)
        idx=0
        result=[]

        self.solve(idx,total,brackets,result)
        return result

        
        