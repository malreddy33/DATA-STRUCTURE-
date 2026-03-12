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
        print(currentnode.data,end="->" if currentnode.prev else "")
        currentnode=currentnode.prev
   

node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)

node1.next=node2
node2.next=node3
node3.next=node4

node2.prev=node1
node3.prev=node2
node4.prev=node3

traverse(node1)
    