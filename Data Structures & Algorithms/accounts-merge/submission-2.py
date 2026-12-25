class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:

        acclen=len(accounts)
        accounts.sort()

        emails=defaultdict(set)
        maps=defaultdict(list)
        for i in range (acclen):
            emails[i]=set(accounts[i][1:])

        parent=[i for i in range(acclen)]
        size=[1]*acclen

        for i in range(acclen):
            for email in accounts[i][1:]:
                maps[email].append(i)

        def find(i:int):

            if parent[i]==i:
                return i
            
            #path compression
            parent[i]=find(parent[i])

            return parent[i]

        def union(id1:int,id2:int):

            root1=find(id1)
            root2=find(id2)

            if root1==root2:
                return
            
            if emails[id2]&emails[id1]==set():
                return
            
            if size[root1]>=size[root2]:
                parent[root2]=root1
                size[root1]+=size[root2]
                emails[root1]|=emails[root2]
            else:
                parent[root1]=root2
                size[root2]+=size[root1]
                emails[root2]|=emails[root1]

        
        for email in maps:
            for i in range(1,len(maps[email])):
                union(maps[email][i-1],maps[email][i])
        
        sol=[]

        for i in range(acclen):
            if i==parent[i]:
                temp=[accounts[i][0]]
                temp.extend(sorted(emails[i]))
                sol.append(temp)
        
        return sol
