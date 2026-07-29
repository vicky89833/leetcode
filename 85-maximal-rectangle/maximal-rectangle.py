class Solution:
    # 2,0#,1,,1
    def largestRectangleArea( self, heights ):
        heights.append(0)

        stack = []
        max_area = 0
        for  i in range( len(heights)):
            #i=3
            while stack and heights[i]< heights[stack[-1]]:#1<2
                height = heights[ stack.pop()]#2
                width = i  if not stack else i- stack[-1] -1 #1
                max_area = max(max_area, height * width)#2
        
            stack.append(i)#[1,2]
        return max_area

       

    def maximalRectangle(self, matrix: List[List[str]]) -> int:

        if not matrix: return 0

        m= len(matrix[0])

        height = [0]*m
        max_area = 0

        for row in matrix:
            for i in range(m):
                if row[i]=='1':
                    height[i] +=1
                else:
                    height[i] =0
            max_area = max(max_area, self.largestRectangleArea(height))

        return max_area

        