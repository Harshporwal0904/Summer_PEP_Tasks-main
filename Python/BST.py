class BST:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

    def insert(root, key):
        if root is None:
            return BST(key)
        
        if key<root.val:
            root.left = BST.insert(root.left,key)
        else:
            root.right = BST.insert(root.right, key)

        return root
    
    def search(root,key):
        if root is None:
            return False
        
        if root.val == key:
            return True
        
        if key<root.val:
            return BST.search(root.left, key)
        
        return BST.search(root.right, key)
        
root = None

numbers = [50,30,20,70,60,80,45,75,65,25]

for num in numbers:
    root = BST.insert(root,num)

print(root.search(340))