class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return []
        my_list=[]
        n= len(matrix)
        top=0
        left=0
        bottom=n-1
        right=len(matrix[0])-1

        while top <= bottom and left <= right:
            for i in range(left, right+1):
                my_list.append(matrix[top][i])
            top+=1
            for i in range(top,bottom+1):
                my_list.append(matrix[i][right])
            right-=1
            if top<=bottom:
                for i in range(right,left-1,-1):
                    my_list.append(matrix[bottom][i])
            bottom-=1
            
            if left <= right:
                for i in range(bottom,top-1,-1):
                    my_list.append(matrix[i][left])
            left+=1

            
        
        return my_list




        