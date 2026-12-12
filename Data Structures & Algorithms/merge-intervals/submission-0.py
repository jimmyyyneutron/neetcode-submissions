class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        result = [intervals[0]]
        for i , j in intervals[1:] :
            if result[-1][1] >= i :
                result[-1][1] = max (result[-1][1] , j)
            else :
                result.append([i,j])
        return result

