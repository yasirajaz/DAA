from graph_maker import Graph
class GraphAlgos:
	def __init__(self):
		pass
	def bfs(self,g,s):
		queue=[]
		traversed=[]
		queue.append(s)
		while len(queue) !=0:
			u=queue.pop(0)
			for x in g[u]:
				if (x not in traversed) and (x not in queue):
					queue.append(x)
			traversed.append(u)
		return traversed
obj=Graph(5)
graph=obj.create_graph()
print(graph)
algo=GraphAlgos()
traversal=algo.bfs(graph,1)
print(traversal)
