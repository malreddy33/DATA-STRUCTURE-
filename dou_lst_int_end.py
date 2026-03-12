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
        print( currentnode.data,end="->")
        if not currentnode.prev:
            break
        currentnode=currentnode.prev
    print("null")

def insert_at_end(head):
    newnode=Node(50)
    if not head:
        return newnode
    
    currentnode=head
    while currentnode.next:
        currentnode=currentnode.next
    
    currentnode.next=newnode
    newnode.prev=currentnode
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

print("after traverse:")
head=insert_at_end(head)
traverse(head)

        
        