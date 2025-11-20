class GraphAlgos:
	def __int__(self):
		pass
	def dfs(self,graph):
		n=len(graph)
		color= ["white"] * n
		parent= ["none"] * n
		print(color)
		print(parent)
		for vertex in range(n):
			if color[vertex]=="white":
				self.dfs_visit(graph,vertex,color,parent)
		return parent
	def dfs_visit(self,graph,vertex,color,parent):
		color[vertex]="gray"
		for x in graph[vertex]:
			if color[x]== "white":
				parent[x]=vertex
				self.dfs_visit(graph,x,color,parent)
		color[vertex]="black"
graph=[[],[2,3,4],[4],[4,5],[]]
obj=GraphAlgos()
traversed=obj.dfs(graph)
print(traversed)
