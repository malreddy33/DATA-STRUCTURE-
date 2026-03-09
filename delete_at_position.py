class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def traverse(head):
    currentnode=head
    while currentnode:
        print(currentnode.data,end="->")
        currentnode=currentnode.next
    print("null")

def delete_at_position(head,pos):
    if head is None:
        return head
    if pos == 0:
        return head.next
    temp=head
    for i in range(pos-1):
        if temp.next is None:
            return head
        temp=temp.next
    if temp.next is not None:
        temp.next=temp.next.next
    return head
        
        
        
        
node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
node5=Node(50)
node1.next=node2
node2.next=node3
node3.next=node4
node4.next=node5
node1=delete_at_position(node1,2)
traverse(node1)
        