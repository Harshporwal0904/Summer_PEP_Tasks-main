class node:
    def __init__(self, data):
        self.data = data
        self.next = None

def count_nodes(head):
    if not head:
        return 0
    
    curr = head
    count = 1
    while(curr!=head):
        count+=1
        curr=curr.next

    return count
