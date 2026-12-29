# BST
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        

class bst:
    def __init__(self):
        self.root=None
    def add(self,root,data):
        if root is None:
            return node(data)
        if data<root.data:
            root.left=self.add(root.left,data)
        elif data>root.data:
            root.right=self.add(root.right,data)
        return root
    
    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)

    def search(self,root,key):
        if root.data==key:
            return True
        elif key<root.data:
            return self.search(root.left,key)
        elif key>root.data:
            return self.search(root.right,key)
        
    def maxx(self,root):
        temp=self.root
        while temp.right:
            temp=temp.right
        return temp.data

    def minn(self,root):
        temp=self.root
        while temp.left:
            temp=temp.left
        return temp.data

    
tree=bst()

values=[20,30,10,40]
for value in values:
    tree.root=tree.add(tree.root,value)

tree.inorder(tree.root)
if tree.search(tree.root,30):
    print("found")
else:
    print("not found")

print(tree.maxx(tree.root))
print(tree.minn(tree.root))
