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
    
def insert_at_position(head,data,position):
    newnode=Node(data)
    if position == 0:
        newnode.next=head
        return head
    
    temp=head
    count=0
    while temp is not None and count< position -1:
        temp=temp.next
        count=count+1
    if temp is None:
        return head
    newnode.next = temp.next
    temp.next=newnode
    return head
    

node1=Node(3)
node2=Node(7)
node3=Node(5)
node4=Node(9)
node1.next=node2
node2.next=node3
node3.next=node4
traverse(node1)
node1=insert_at_position(node1,10,3)
traverse(node1)
