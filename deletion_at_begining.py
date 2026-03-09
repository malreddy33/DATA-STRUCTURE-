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
def delete_at_beg(head):
    temp=head
    head=head.next
    temp.next=None
    del temp
    return head

node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
node1.next=node2
node2.next=node3
node3.next=node4
print(traverse(node1))
node1=delete_at_beg(node1)
traverse(node1)