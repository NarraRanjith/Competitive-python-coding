#Leetcode 240
import math
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        if(rows+cols<=rows*math.log2(cols)):
            r=0
            c=cols-1
            while(r<rows and c>-1):
                if(matrix[r][c]==target):
                    return True
                elif(matrix[r][c]<target):
                    r+=1
                else:
                    c-=1
            return False
        else:
            def binary_search(row, target):
                l, r = 0, len(row) - 1
                while l <= r:
                    mid = (l + r) // 2
                    if row[mid] == target:
                        return True
                    elif row[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
                return False
            for row in matrix:
                if row[0] <= target <= row[-1]:  
                    if binary_search(row, target):
                        return True
            return False
