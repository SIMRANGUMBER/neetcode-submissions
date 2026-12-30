class Solution:
    def isValid(self, s: str) -> bool:
        st= []
        if len(s) < 2:
            return False
        for c in s:
            if  c in '({[':
                st.append(c)
            elif  c == ')' :
                if not st or st[-1] != '(':
                    return False
                else:
                    st.pop()
            elif c == '}' :
                if not st or st[-1] != '{':
                    return False
                else:
                    st.pop()
            elif c == ']' :
                if not st or st[-1] != '[':
                    return False
                else:
                    st.pop()
            
        return not st;
            
        