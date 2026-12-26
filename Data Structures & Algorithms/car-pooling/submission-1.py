class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        points = []
        for passengers, start, end in trips:
            points.append([start, passengers])
            points.append([end, -passengers])
        points.sort(key = lambda x: (x[0], x[1]))
        currSum = 0
        for point in points:
            currSum += point[1]
            if currSum > capacity:
                return False
        return True
        
