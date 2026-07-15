graph={
    'A':['B','C'],
    'B':['D'],
    'C':['E'],
    'D':['F'],
    'E':['F'],
    'F':[]
    }
queue=[]
visited=[]
def bfs(visited,graph,node):
    visited.append(node)
    queue.append(node)
    while queue:
        n=queue.pop(0)
        print(n,end=" ")
        for neighbour in graph[n]:
            if neighbour not in visited:
             visited.append(neighbour)
            queue.append(neighbour)
bfs(visited,graph,'A')
