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
    
def insert_at_end(head):
    newnode=Node(6)
    if head is None:
        return newnode
    temp=head
    while temp.next is not None:
        temp=temp.next
        
    temp.next=newnode
    return head
    

node1=Node(3)
node2=Node(7)
node3=Node(5)
node4=Node(9)
node1.next=node2
node2.next=node3
node3.next=node4
node1=insert_at_end(node1)
traverse(node1)
