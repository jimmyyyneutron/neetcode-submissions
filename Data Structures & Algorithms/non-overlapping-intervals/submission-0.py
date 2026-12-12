class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        last_end = intervals[0][-1]
        kept = 1 
        for i , j in intervals[1:] :
            if last_end <= i :
                last_end = j 
                kept +=1 
        return len(intervals) - kept