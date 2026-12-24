class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n=len(edges)+1
        parent=[i for i in range(n)]
        rank=[0 for i in range(n)]

        def find(n:int):
            if parent[n]==n:
                return n

            parent[n]=find(parent[n])
            return parent[n]


        def union(cand1:int,cand2:int):

            par1=find(cand1)
            par2=find(cand2)

            if rank[par1]>rank[par2]:
                parent[par2]=par1
            elif rank[par1]<rank[par2]:
                parent[par1]=par2
            else:
                parent[par2]=par1
                rank[par1]+=1

        for a,b in edges:
            if find(a)==find(b):
                return[a,b]
            else:
                union(a,b)
