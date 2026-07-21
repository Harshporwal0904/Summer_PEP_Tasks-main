class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def print_in_order(node):
    if node is None:
        return 
    print_in_order(node.left)
    print(node.data, end=" ")
    print_in_order(node.right)


def print_pre_order(node):
    if node is None:
        return 
    print(node.data, end=" ")
    print_pre_order(node.left)
    print_pre_order(node.right)

def print_post_order(node):
    if node is None:
        return
    print_post_order(node.left)
    print_post_order(node.right)
    print(node.data, end = " ")
    


root = TreeNode(10)
left_child = TreeNode(15)
right_child = TreeNode(20)
root.left = left_child
root.right = right_child

# print(f"Root Data: {root.data}")
# print(f"Left Child: {root.left.data}")
# print(f"Right Child: {root.right.data}")


print(print_pre_order(root))
print(print_in_order(root))
print(print_post_order(root))

