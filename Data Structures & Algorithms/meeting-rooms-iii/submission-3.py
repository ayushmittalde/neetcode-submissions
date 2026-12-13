import heapq as h
class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        
        available=[]
        goingOn=[]

        for i in range(n):
            available.append((i,0))
        
        h.heapify(available)

        meetings.sort()
        time=meetings[0][0]
        i=0
        maxRoom=0
        maxCount=0
        while i<len(meetings): 
            
            while goingOn and goingOn[0][0]<=meetings[i][0]:
                _,room,count=h.heappop(goingOn)
                h.heappush(available , (room,count))
            
            if not available :
                endtime,room,count=h.heappop(goingOn)
                h.heappush(available,(room,count))
                meetings[i][1]=endtime+meetings[i][1]-meetings[i][0]
            
            room,count=h.heappop(available)
            h.heappush(goingOn,(meetings[i][1],room,count+1))

            if (count+1>maxCount) or (maxCount==count+1 and room<maxRoom):
                maxCount=count+1
                maxRoom=room

            i+=1
            
        print(available)
        print(goingOn)

        return maxRoom
