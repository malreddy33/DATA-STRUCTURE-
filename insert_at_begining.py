class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def traverse(head):
    currentnode=head
    while currentnode:
        print(currentnode.data,end='->')
        currentnode=currentnode.next
    print("null")
    
def insert_at_beg(head):
    newnode=Node(6)
    newnode.next=head
    return newnode
    
    
    
node1=Node(3)
node2=Node(7)
node3=Node(5)
node4=Node(9)
node1.next=node2
node2.next=node3
node3.next=node4
node1=insert_at_beg(node1)
traverse(node1)
