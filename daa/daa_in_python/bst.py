class bst:
	def __init__(self,root_data):
		self.root=None
	class node:
		def __init__(self,data):
			self.left=None
			self.data=data
			self.right=None
	def create_tree(self,no_of_nodes):
		for i in range(no_of_nodes):
			data=int(input("Enter the node:"))
			if i==0:
				self.root=self.node(data)
			else:
				temp=self.root  #current node =temp
				p=self.root #previous node
				while temp!=None:
					p=temp
					if data<temp.data:
						temp=temp.left
					else:
						temp=temp.right
				if data<p.data:
					p.left=self.node(data)
				else:
					p.right=self.node(data)
	def  level_traversal(self):
		if self.root==None:
			return
		queue=[]
		traversed=[]
		queue.append(self.root)
		while len(queue)!=0:
				temp=queue.pop(0)
			#traversed.append(temp.data)
			traversed.append(queue.pop(0))
			if temp.left is not None:
				queue.append(temp.left)
			if temp.right is not None:
				queue.append(temp.right)
		return traversed
bs=bst(50)
bs.create_tree(5)
traversed=bs.level_traversal()
print(traversed)
