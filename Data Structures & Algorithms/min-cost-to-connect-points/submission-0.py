class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        total = 0
        visited = set()
        minHeap = [[0,0]]

        while len(visited) < len(points):
            cost , i = heapq.heappop(minHeap)
            if i in visited :
                continue 
            total += cost 
            visited.add(i)
            for j in range(len(points)):
                if j not in visited:
                    x1, y1 = points[i]
                    x2, y2 = points[j]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(minHeap , [dist , j])
        return total
