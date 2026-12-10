import heapq as h
class Twitter:

    def __init__(self):
        self.followMap=defaultdict(set)
        self.tweet=defaultdict(list)
        self.tweetCount=0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet[userId].append((self.tweetCount,tweetId))
        self.tweetCount+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        posts=self.tweet[userId].copy()
        for member in self.followMap[userId]:
            posts.extend(self.tweet[member].copy())
        
        h.heapify_max(posts)

        sol=[]
        i=0
        while posts and i<10:
            sol.append(h.heappop_max(posts)[1])
            i+=1

        return sol

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        try:
            self.followMap[followerId].remove(followeeId)
        except:
            return