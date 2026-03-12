class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None

def traverse(head):
    currentnode=head
    tail=None
    
    while currentnode:
        print(currentnode.data,end="->")
        
        if not currentnode.next:
            tail=currentnode
        currentnode=currentnode.next

    currentnode=tail
    while currentnode:
        print(currentnode.data,end="->")
        currentnode=currentnode.prev
    print("null")

def delete_at_beg(head):
    if not head or not head.next:
        return None
    
    temp=head
    head=head.next
    head.prev=None
    temp.next=None
    
    return head

node1=Node(1)
node2=Node(2)
node3=Node(3)
node4=Node(4)

node1.next=node2
node2.next=node3
node3.next=node4

node2.prev=node1
node3.prev=node2
node4.prev=node3

head=node1
print("first traversal:")
traverse(head)

print("after deletion:")
head=delete_at_beg(head)
traverse(head)
    
    