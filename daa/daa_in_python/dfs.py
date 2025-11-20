from graph_maker import Graph
class GraphAlgos:
	def __init__(self):
		pass
	def dfs(self,g,start):
		stack=[]
		traversed=[]
		stack.append(start)
		while len(stack) != 0:
			v=stack.pop()
			if v not in traversed: #current visited vertex
				traversed.append(v)
			for element in g[v]: #adjacent of u
				if (element not in traversed):
					stack.append(element)
					continue
		return traversed
obj=Graph(5)
graph=obj.create_graph()
#print(graph)
#graph=[0,[2,4,3],[1,4],[1,4,5],[1,2,3,5],[3,4]]
#graph=[[],[2,3,4],[4],[4,5],[5],[]]
print(graph)
algo=GraphAlgos()
traversal=algo.dfs(graph,1)
print(traversal)
