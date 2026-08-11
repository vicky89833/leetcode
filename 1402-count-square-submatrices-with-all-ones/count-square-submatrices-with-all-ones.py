class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        dedup=[[ 0 for i in range(len(matrix[0])) ] for j in range(len(matrix))]
        result=0
        # start filling the dedup
        # all values inside the row 0 is as it is in matrix
        # all values inside the cl 0 = as it is in matrix

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                print(matrix[i][j])
                if i ==0:
                    dedup[i][j]=matrix[i][j]
                    
                elif j == 0:
                    dedup[i][j]=matrix[i][0]

                else:
                    if matrix[i][j] == 0:
                        dedup[i][j]=0
                    else:
                       dedup[i][j]= 1+  min(dedup[i-1][j], dedup[i-1][j-1], dedup[i][j-1]) 

                result += dedup[i][j]
        return result
                


        
        