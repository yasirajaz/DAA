class bst:
	def __init__(self,root_data):
		self.root=self.node(root_data)
	class node:
		def __init__(self,data):
			self.left=None
			self.data=data
			self.right=None
	def createtree(self):
		return self.root
bs=bst(50)
root=bs.createtree()
print(root.data)
