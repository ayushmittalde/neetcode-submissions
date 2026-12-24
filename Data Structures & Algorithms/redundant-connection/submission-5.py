class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n=len(edges)+1
        parent=[i for i in range(n)]
        size=[1 for i in range(n)]

        def find(n:int):
            if parent[n]==n:
                return n

            parent[n]=find(parent[n])
            return parent[n]


        def union(cand1:int,cand2:int):

            par1=find(cand1)
            par2=find(cand2)

            if size[par1]>=size[par2]:
                parent[par2]=par1
                size[par1]+=size[par2]
            else :
                parent[par1]=par2
                size[par2]+=size[par1]


        for a,b in edges:
            if find(a)==find(b):
                return[a,b]
            else:
                union(a,b)
